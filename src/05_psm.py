"""Estimate Propensity Score Matching, IPW, and Doubly Robust (AIPW) ATTs.

Purpose:
    Fit logistic propensity score model (statsmodels), compute naive weighted
    differences, and estimate survey-weighted ATTs across four specifications:
      1. PSM 1:1 nearest-neighbour with replacement, caliper 0.2*SD(logit)
         (shown for reference; naive/cluster bootstrap is not valid per
         Abadie & Imbens 2008).
      2. PSM 1:5 nearest-neighbour with replacement, caliper 0.2*SD(logit),
         plus WLS regression adjustment on the matched sample (matching weights * V1028).
      3. IPW for the ATT: treated weight = V1028, control weight = V1028 * ps/(1-ps),
         propensity score trimmed to [0.01, 0.99].
      4. Doubly Robust (AIPW) for the ATT combining trimmed IPW weights and
         survey-weighted control outcome regression.
    Compute 95% CIs and SEs via UPA cluster bootstrap (n_boot=500, seed=42),
    re-estimating the PS in each replicate. Produce balance tables/Love plot
    (before, after 1:5, after IPW) and propensity score overlap figure.
Inputs:
    config/config.yaml
    data/processed/analysis_sample.parquet
Outputs:
    results/tables/ps_model_coefficients.csv
    results/tables/balance.csv
    results/tables/att_results.csv
    results/figures/love_plot.png
    results/figures/ps_overlap.png
How to run:
    python src/05_psm.py
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config, resolve_path, set_seed, setup_logging

CANDIDATE_COVARIATES = [
    "age",
    "age_sq",
    "female",
    "race_black",
    "race_brown",
    "race_other",
    "urban",
    "area_rest_rm",
    "area_rest_ride",
    "area_rest_uf",
    "hh_pos_spouse",
    "hh_pos_child",
    "hh_pos_other",
    "hh_size",
]

OUTCOMES = ["employed", "formal", "formal_strict"]

ESTIMATOR_1TO1_REF = "PSM 1:1 (bootstrap not valid — Abadie & Imbens 2008; shown for reference)"
ESTIMATOR_1TO5_RA = "PSM 1:5 + regression adjustment"
ESTIMATOR_IPW = "IPW (ATT, trimmed [0.01, 0.99])"
ESTIMATOR_AIPW = "Doubly robust (AIPW, trimmed [0.01, 0.99])"

PS_TRIM_LOW = 0.01
PS_TRIM_HIGH = 0.99


def _safe_logit(ps: np.ndarray) -> np.ndarray:
    """Compute logit(ps) with clipping at boundaries to avoid +/-inf."""
    clipped = np.clip(ps, 1e-12, 1.0 - 1e-12)
    return np.log(clipped / (1.0 - clipped))


def _fit_logit_arrays(
    X_raw: np.ndarray,
    y: np.ndarray,
    col_names: list[str],
) -> tuple[np.ndarray, Any, list[str]]:
    """Fit statsmodels Logit on numpy arrays, dropping any zero-variance columns safely."""
    variances = np.var(X_raw, axis=0)
    keep_mask = variances > 1e-12
    X_use = X_raw[:, keep_mask]
    used_cols = [c for c, k in zip(col_names, keep_mask) if k]
    X_design = sm.add_constant(X_use, has_constant="add")

    model = sm.Logit(y, X_design)
    try:
        res = model.fit(disp=False, maxiter=200)
        if not bool(res.mle_retvals.get("converged", True)):
            res = model.fit(method="bfgs", disp=False, maxiter=500)
    except Exception:
        res = model.fit(method="bfgs", disp=False, maxiter=500)

    ps = np.asarray(res.predict(X_design), dtype=float)
    return ps, res, ["const"] + used_cols


def fit_propensity_model(
    df: pd.DataFrame,
    treatment_col: str,
    covariate_cols: list[str],
) -> tuple[pd.Series, pd.DataFrame]:
    """Fit logistic regression in statsmodels and return propensity scores and coef table."""
    X_raw = df[covariate_cols].to_numpy(dtype=float)
    y = df[treatment_col].to_numpy(dtype=float)

    ps_arr, res, term_names = _fit_logit_arrays(X_raw, y, covariate_cols)
    conf = res.conf_int()

    coef_df = pd.DataFrame(
        {
            "term": term_names,
            "coef": np.asarray(res.params, dtype=float),
            "std_err": np.asarray(res.bse, dtype=float),
            "z_stat": np.asarray(res.tvalues, dtype=float),
            "p_value": np.asarray(res.pvalues, dtype=float),
            "ci_low": np.asarray(conf[:, 0], dtype=float),
            "ci_high": np.asarray(conf[:, 1], dtype=float),
            "odds_ratio": np.exp(np.asarray(res.params, dtype=float)),
        }
    )
    return pd.Series(ps_arr, index=df.index, name="ps"), coef_df


def _match_1tok_arrays(
    logit_ps: np.ndarray,
    treatment: np.ndarray,
    caliper_sd_multiplier: float,
    ratio: int = 1,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, float]:
    """Exact vectorized 1:k nearest-neighbour matching on 1-D logit(PS) with replacement."""
    t_idx = np.flatnonzero(treatment == 1)
    c_idx = np.flatnonzero(treatment == 0)

    if len(t_idx) == 0 or len(c_idx) == 0:
        empty_i = np.array([], dtype=int)
        empty_f = np.array([], dtype=float)
        return empty_i, empty_i, empty_f, empty_f, 0.0

    caliper = float(caliper_sd_multiplier) * float(np.std(logit_ps, ddof=1))
    logit_t = logit_ps[t_idx]
    logit_c = logit_ps[c_idx]

    order = np.argsort(logit_c, kind="mergesort")
    sorted_c = logit_c[order]
    sorted_c_idx = c_idx[order]
    n_c = len(sorted_c)

    pos = np.searchsorted(sorted_c, logit_t, side="left")

    if ratio == 1:
        left_pos = np.clip(pos - 1, 0, n_c - 1)
        right_pos = np.clip(pos, 0, n_c - 1)
        dist_left = np.abs(logit_t - sorted_c[left_pos])
        dist_right = np.abs(logit_t - sorted_c[right_pos])
        choose_left = dist_left <= dist_right
        best_pos = np.where(choose_left, left_pos, right_pos)
        best_dist = np.where(choose_left, dist_left, dist_right)

        within = best_dist <= caliper
        m_t = t_idx[within]
        m_c = sorted_c_idx[best_pos[within]]
        m_d = best_dist[within]
        m_share = np.ones(len(m_t), dtype=float)
        pct = 100.0 * float(len(m_t)) / float(len(t_idx))
        return m_t, m_c, m_d, m_share, pct

    # In a sorted 1-D array, the k nearest neighbours of x lie within [pos - k, pos + k)
    m_t_list: list[int] = []
    m_c_list: list[int] = []
    m_d_list: list[float] = []
    m_s_list: list[float] = []
    matched_treated = 0

    for idx_in_t, ti in enumerate(t_idx):
        p = int(pos[idx_in_t])
        lo = max(0, p - ratio)
        hi = min(n_c, p + ratio)
        cand_dists = np.abs(logit_t[idx_in_t] - sorted_c[lo:hi])
        valid_local = np.flatnonzero(cand_dists <= caliper)
        if len(valid_local) == 0:
            continue
        matched_treated += 1
        k_use = min(ratio, len(valid_local))
        nearest = valid_local[np.argsort(cand_dists[valid_local], kind="mergesort")[:k_use]]
        share = 1.0 / float(k_use)
        for loc in nearest:
            m_t_list.append(int(ti))
            m_c_list.append(int(sorted_c_idx[lo + int(loc)]))
            m_d_list.append(float(cand_dists[loc]))
            m_s_list.append(share)

    pct = 100.0 * float(matched_treated) / float(len(t_idx))
    return (
        np.asarray(m_t_list, dtype=int),
        np.asarray(m_c_list, dtype=int),
        np.asarray(m_d_list, dtype=float),
        np.asarray(m_s_list, dtype=float),
        pct,
    )


def match_nearest_neighbor(
    ps: pd.Series,
    treatment: pd.Series,
    caliper_sd_multiplier: float,
    ratio: int = 1,
    replace: bool = True,
) -> tuple[pd.DataFrame, float]:
    """Match treated to controls on logit(PS) within caliper; return matches and % matched."""
    if not replace:
        raise NotImplementedError("Only matching with replacement is implemented.")
    logit_ps = _safe_logit(ps.to_numpy(dtype=float))
    treat_arr = treatment.to_numpy(dtype=int)
    m_t, m_c, m_d, m_share, pct = _match_1tok_arrays(
        logit_ps, treat_arr, caliper_sd_multiplier, ratio=ratio
    )
    matches = pd.DataFrame(
        {
            "treated_pos": m_t,
            "control_pos": m_c,
            "distance_logit": m_d,
            "pair_weight_share": m_share,
        }
    )
    return matches, pct


def _weighted_mean_var(x: np.ndarray, w: np.ndarray) -> tuple[float, float]:
    """Compute weighted mean and weighted variance."""
    w_sum = float(np.sum(w))
    mean = float(np.sum(w * x) / w_sum)
    var = float(np.sum(w * (x - mean) ** 2) / w_sum)
    return mean, var


def _kish_ess(weights: np.ndarray) -> float:
    """Compute Kish effective sample size for weighted observations."""
    pos = weights[weights > 0]
    if len(pos) == 0:
        return 0.0
    s = float(np.sum(pos))
    s2 = float(np.sum(pos ** 2))
    return (s * s) / s2 if s2 > 0 else 0.0


def _effective_matched_controls(control_pos: np.ndarray, control_weights: np.ndarray) -> float:
    """Compute Kish ESS of matched controls aggregating weights per unique control unit."""
    if len(control_pos) == 0:
        return 0.0
    agg = pd.Series(control_weights).groupby(control_pos).sum().to_numpy(dtype=float)
    return _kish_ess(agg)


def _estimate_1to1_att(
    y: np.ndarray,
    w: np.ndarray,
    m_t: np.ndarray,
    m_c: np.ndarray,
) -> float:
    """Compute weighted ATT for 1:1 matching using treated units' V1028 weights."""
    w_pair = w[m_t]
    return float(np.sum(w_pair * (y[m_t] - y[m_c])) / np.sum(w_pair))


def _estimate_1to5_ra_att(
    Y: np.ndarray,
    X: np.ndarray,
    w: np.ndarray,
    m_t: np.ndarray,
    m_c: np.ndarray,
    m_share: np.ndarray,
) -> np.ndarray:
    """Estimate ATT by WLS of outcome on treated + covariates on the 1:5 matched sample.

    Matched treated units enter once with weight V1028_i; each matched control
    enters with inherited weight (1/k_i) * V1028_i so total matched control
    weight equals total matched treated weight.
    """
    if len(m_t) == 0:
        return np.full(Y.shape[1], np.nan, dtype=float)

    unique_mt = np.unique(m_t)
    t_wls = np.concatenate([np.ones(len(unique_mt)), np.zeros(len(m_c))])
    X_wls = np.vstack([X[unique_mt], X[m_c]])
    Y_wls = np.vstack([Y[unique_mt], Y[m_c]])
    wt_wls = np.concatenate([w[unique_mt], w[m_t] * m_share])

    # Drop any zero-variance covariate columns in the matched sample before WLS
    var_x = np.var(X_wls, axis=0)
    X_use = X_wls[:, var_x > 1e-12]
    design = np.column_stack([np.ones(len(t_wls)), t_wls, X_use])

    sw = np.sqrt(wt_wls)
    coef_mat, *_ = np.linalg.lstsq(design * sw[:, None], Y_wls * sw[:, None], rcond=None)
    return np.asarray(coef_mat[1, :], dtype=float)


def _estimate_ipw_and_aipw_att(
    Y: np.ndarray,
    X: np.ndarray,
    treat: np.ndarray,
    w: np.ndarray,
    ps: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute Hájek IPW ATT, Doubly Robust (AIPW) ATT, and trimmed IPW control weights."""
    ps_trim = np.clip(ps, PS_TRIM_LOW, PS_TRIM_HIGH)
    t_mask = treat == 1
    c_mask = treat == 0

    w_t = w[t_mask]
    w_c_ipw = w[c_mask] * (ps_trim[c_mask] / (1.0 - ps_trim[c_mask]))

    sum_wt = float(np.sum(w_t))
    sum_wc_ipw = float(np.sum(w_c_ipw))

    Y_t = Y[t_mask]
    Y_c = Y[c_mask]
    ipw_att = np.sum(w_t[:, None] * Y_t, axis=0) / sum_wt - np.sum(w_c_ipw[:, None] * Y_c, axis=0) / sum_wc_ipw

    # Survey-weighted linear outcome model mu_0(X) fitted on controls
    X_c = X[c_mask]
    var_c = np.var(X_c, axis=0)
    keep_c = var_c > 1e-12
    Xd_all = np.column_stack([np.ones(len(X)), X[:, keep_c]])
    Xd_c = Xd_all[c_mask]

    sw_c = np.sqrt(w[c_mask])
    beta0, *_ = np.linalg.lstsq(Xd_c * sw_c[:, None], Y_c * sw_c[:, None], rcond=None)
    mu0_all = Xd_all @ beta0

    resid_t = Y_t - mu0_all[t_mask]
    resid_c = Y_c - mu0_all[c_mask]
    aipw_att = (
        np.sum(w_t[:, None] * resid_t, axis=0) / sum_wt
        - np.sum(w_c_ipw[:, None] * resid_c, axis=0) / sum_wc_ipw
    )
    return np.asarray(ipw_att, dtype=float), np.asarray(aipw_att, dtype=float), w_c_ipw


def compute_all_balance(
    df: pd.DataFrame,
    matches_1to1: pd.DataFrame,
    matches_1to5: pd.DataFrame,
    ps: pd.Series,
    treatment_col: str,
    weight_col: str,
    covariate_cols: list[str],
    threshold: float = 0.1,
) -> pd.DataFrame:
    """Compute survey-weighted SMDs before, after 1:1, after 1:5, and after IPW."""
    treat = df[treatment_col].to_numpy(dtype=int)
    t_mask = treat == 1
    c_mask = ~t_mask
    w = df[weight_col].to_numpy(dtype=float)

    m1_t = matches_1to1["treated_pos"].to_numpy(dtype=int)
    m1_c = matches_1to1["control_pos"].to_numpy(dtype=int)
    w1_pair = w[m1_t]

    m5_t = matches_1to5["treated_pos"].to_numpy(dtype=int)
    m5_c = matches_1to5["control_pos"].to_numpy(dtype=int)
    w5_pair = w[m5_t] * matches_1to5["pair_weight_share"].to_numpy(dtype=float)
    unique_m5_t = np.unique(m5_t)
    w5_t = w[unique_m5_t]

    ps_trim = np.clip(ps.to_numpy(dtype=float), PS_TRIM_LOW, PS_TRIM_HIGH)
    w_c_ipw = w[c_mask] * (ps_trim[c_mask] / (1.0 - ps_trim[c_mask]))

    rows: list[dict[str, Any]] = []
    for col in covariate_cols:
        x = df[col].to_numpy(dtype=float)
        mt_pre, vt_pre = _weighted_mean_var(x[t_mask], w[t_mask])
        mc_pre, vc_pre = _weighted_mean_var(x[c_mask], w[c_mask])
        pooled_sd = float(np.sqrt(max((vt_pre + vc_pre) / 2.0, 1e-16)))

        smd_before = (mt_pre - mc_pre) / pooled_sd

        mt_1, _ = _weighted_mean_var(x[m1_t], w1_pair)
        mc_1, _ = _weighted_mean_var(x[m1_c], w1_pair)
        smd_1to1 = (mt_1 - mc_1) / pooled_sd

        mt_5, _ = _weighted_mean_var(x[unique_m5_t], w5_t)
        mc_5, _ = _weighted_mean_var(x[m5_c], w5_pair)
        smd_1to5 = (mt_5 - mc_5) / pooled_sd

        mc_ipw, _ = _weighted_mean_var(x[c_mask], w_c_ipw)
        smd_ipw = (mt_pre - mc_ipw) / pooled_sd

        rows.append(
            {
                "covariate": col,
                "mean_treated_before": mt_pre,
                "mean_control_before": mc_pre,
                "smd_before": smd_before,
                "abs_smd_before": abs(smd_before),
                "mean_control_1to1": mc_1,
                "smd_1to1": smd_1to1,
                "abs_smd_1to1": abs(smd_1to1),
                "mean_control_1to5": mc_5,
                "smd_1to5": smd_1to5,
                "abs_smd_1to5": abs(smd_1to5),
                "mean_control_ipw": mc_ipw,
                "smd_ipw": smd_ipw,
                "abs_smd_ipw": abs(smd_ipw),
                "balanced_1to5": abs(smd_1to5) < threshold,
                "balanced_ipw": abs(smd_ipw) < threshold,
            }
        )

    return pd.DataFrame(rows)


def estimate_all_att_cluster_bootstrap(
    df: pd.DataFrame,
    outcome_cols: list[str],
    treatment_col: str,
    weight_col: str,
    psu_col: str,
    covariate_cols: list[str],
    caliper_sd_multiplier: float,
    n_boot: int,
    seed: int,
    logger: logging.Logger,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.DataFrame, pd.DataFrame]:
    """Estimate all four ATT specs + UPA cluster bootstrap 95% CIs and balance."""
    ps_point, coef_df = fit_propensity_model(df, treatment_col, covariate_cols)
    ps_arr = ps_point.to_numpy(dtype=float)
    logit_point = _safe_logit(ps_arr)

    treat_full = df[treatment_col].to_numpy(dtype=int)
    w_full = df[weight_col].to_numpy(dtype=float)
    X_full = df[covariate_cols].to_numpy(dtype=float)
    Y_full = df[outcome_cols].to_numpy(dtype=float)

    # Point matches for 1:1 and 1:5
    m1_t, m1_c, m1_d, m1_s, pct1 = _match_1tok_arrays(logit_point, treat_full, caliper_sd_multiplier, ratio=1)
    m5_t, m5_c, m5_d, m5_s, pct5 = _match_1tok_arrays(logit_point, treat_full, caliper_sd_multiplier, ratio=5)

    matches_1to1 = pd.DataFrame(
        {"treated_pos": m1_t, "control_pos": m1_c, "distance_logit": m1_d, "pair_weight_share": m1_s}
    )
    matches_1to5 = pd.DataFrame(
        {"treated_pos": m5_t, "control_pos": m5_c, "distance_logit": m5_d, "pair_weight_share": m5_s}
    )

    balance_df = compute_all_balance(
        df=df,
        matches_1to1=matches_1to1,
        matches_1to5=matches_1to5,
        ps=ps_point,
        treatment_col=treatment_col,
        weight_col=weight_col,
        covariate_cols=covariate_cols,
        threshold=0.1,
    )

    max_smd_1to1 = float(balance_df["abs_smd_1to1"].max())
    max_smd_1to5 = float(balance_df["abs_smd_1to5"].max())
    max_smd_ipw = float(balance_df["abs_smd_ipw"].max())

    # Naive weighted diffs
    t_mask = treat_full == 1
    c_mask = ~t_mask
    naive_diffs = (
        np.sum(w_full[t_mask, None] * Y_full[t_mask], axis=0) / np.sum(w_full[t_mask])
        - np.sum(w_full[c_mask, None] * Y_full[c_mask], axis=0) / np.sum(w_full[c_mask])
    )

    # Point ATTs
    att_1to1_pt = np.array(
        [_estimate_1to1_att(Y_full[:, j], w_full, m1_t, m1_c) for j in range(len(outcome_cols))],
        dtype=float,
    )
    att_1to5_ra_pt = _estimate_1to5_ra_att(Y_full, X_full, w_full, m5_t, m5_c, m5_s)
    att_ipw_pt, att_aipw_pt, w_c_ipw = _estimate_ipw_and_aipw_att(Y_full, X_full, treat_full, w_full, ps_arr)

    n_treated_total = int(t_mask.sum())
    n_treated_1to1 = int(len(np.unique(m1_t)))
    n_treated_1to5 = int(len(np.unique(m5_t)))
    ess_1to1 = _effective_matched_controls(m1_c, w_full[m1_t] * m1_s)
    ess_1to5 = _effective_matched_controls(m5_c, w_full[m5_t] * m5_s)
    ess_ipw = _kish_ess(w_c_ipw)

    logger.info(
        "1:1 matched: %d/%d (%.2f%%), unique controls=%d, control ESS=%.1f, max |SMD|=%.4f",
        n_treated_1to1, n_treated_total, pct1, len(np.unique(m1_c)), ess_1to1, max_smd_1to1,
    )
    logger.info(
        "1:5 matched: %d/%d (%.2f%%), unique controls=%d, control ESS=%.1f, max |SMD|=%.4f",
        n_treated_1to5, n_treated_total, pct5, len(np.unique(m5_c)), ess_1to5, max_smd_1to5,
    )
    logger.info(
        "IPW (trimmed [%.2f, %.2f]): treated=%d, control ESS=%.1f, max |SMD|=%.4f",
        PS_TRIM_LOW, PS_TRIM_HIGH, n_treated_total, ess_ipw, max_smd_ipw,
    )

    # Pre-split arrays by UPA cluster for fast cluster bootstrap
    upa_codes = df[psu_col].to_numpy()
    _, inverse_idx = np.unique(upa_codes, return_inverse=True)
    n_clusters = int(inverse_idx.max()) + 1

    cluster_slices: list[tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
    for c_i in range(n_clusters):
        idx = np.flatnonzero(inverse_idx == c_i)
        cluster_slices.append((X_full[idx], treat_full[idx], w_full[idx], Y_full[idx]))

    logger.info(
        "Starting cluster bootstrap across all estimators: n_boot=%d, clusters(UPA)=%d, seed=%d",
        n_boot, n_clusters, seed,
    )
    rng = np.random.default_rng(seed)
    n_out = len(outcome_cols)
    boot_1to1 = np.full((n_boot, n_out), np.nan, dtype=float)
    boot_1to5 = np.full((n_boot, n_out), np.nan, dtype=float)
    boot_ipw = np.full((n_boot, n_out), np.nan, dtype=float)
    boot_aipw = np.full((n_boot, n_out), np.nan, dtype=float)

    for b in range(n_boot):
        sampled = rng.integers(0, n_clusters, size=n_clusters)
        X_b = np.vstack([cluster_slices[c][0] for c in sampled])
        t_b = np.concatenate([cluster_slices[c][1] for c in sampled])
        w_b = np.concatenate([cluster_slices[c][2] for c in sampled])
        Y_b = np.vstack([cluster_slices[c][3] for c in sampled])

        if (t_b == 1).sum() < 5 or (t_b == 0).sum() < 5:
            continue

        try:
            ps_b, _, _ = _fit_logit_arrays(X_b, t_b.astype(float), covariate_cols)
            logit_b = _safe_logit(ps_b)

            # 1:1 reference
            mt1_b, mc1_b, _, _, _ = _match_1tok_arrays(logit_b, t_b, caliper_sd_multiplier, ratio=1)
            if len(mt1_b) > 0:
                boot_1to1[b, :] = [
                    _estimate_1to1_att(Y_b[:, j], w_b, mt1_b, mc1_b) for j in range(n_out)
                ]

            # 1:5 + regression adjustment
            mt5_b, mc5_b, _, ms5_b, _ = _match_1tok_arrays(logit_b, t_b, caliper_sd_multiplier, ratio=5)
            if len(mt5_b) > 0:
                boot_1to5[b, :] = _estimate_1to5_ra_att(Y_b, X_b, w_b, mt5_b, mc5_b, ms5_b)

            # IPW and AIPW
            ipw_b, aipw_b, _ = _estimate_ipw_and_aipw_att(Y_b, X_b, t_b, w_b, ps_b)
            boot_ipw[b, :] = ipw_b
            boot_aipw[b, :] = aipw_b
        except Exception:
            continue

    specs = [
        (ESTIMATOR_1TO1_REF, att_1to1_pt, boot_1to1, max_smd_1to1, n_treated_1to1, ess_1to1),
        (ESTIMATOR_1TO5_RA, att_1to5_ra_pt, boot_1to5, max_smd_1to5, n_treated_1to5, ess_1to5),
        (ESTIMATOR_IPW, att_ipw_pt, boot_ipw, max_smd_ipw, n_treated_total, ess_ipw),
        (ESTIMATOR_AIPW, att_aipw_pt, boot_aipw, max_smd_ipw, n_treated_total, ess_ipw),
    ]

    rows: list[dict[str, Any]] = []
    for j, out_col in enumerate(outcome_cols):
        for est_name, pt_arr, boot_mat, max_smd, n_t_eff, n_c_eff in specs:
            vals = boot_mat[:, j]
            vals = vals[~np.isnan(vals)]
            ci_low, ci_high = np.percentile(vals, [2.5, 97.5])
            boot_se = float(np.std(vals, ddof=1))
            rows.append(
                {
                    "outcome": out_col,
                    "estimator": est_name,
                    "naive_diff": float(naive_diffs[j]),
                    "att": float(pt_arr[j]),
                    "boot_se": boot_se,
                    "ci_low": float(ci_low),
                    "ci_high": float(ci_high),
                    "max_abs_smd_after": max_smd,
                    "n_treated": int(n_t_eff),
                    "n_controls_effective": round(float(n_c_eff), 2),
                }
            )

    return pd.DataFrame(rows), balance_df, ps_point, coef_df, matches_1to5


def plot_love_plot(
    balance_df: pd.DataFrame,
    threshold: float,
    output_path: Path,
    logger: logging.Logger,
) -> None:
    """Save Love plot comparing SMDs before, after 1:5 matching, and after IPW."""
    plot_df = balance_df.sort_values("abs_smd_before", ascending=True).reset_index(drop=True)
    y = np.arange(len(plot_df))

    fig, ax = plt.subplots(figsize=(8.8, 5.8), dpi=150)
    ax.scatter(
        plot_df["abs_smd_before"],
        y,
        color="#d62728",
        marker="o",
        s=55,
        label="Before (weighted)",
        zorder=3,
    )
    ax.scatter(
        plot_df["abs_smd_1to5"],
        y,
        color="#1f77b4",
        marker="s",
        s=52,
        label="After 1:5 NN matching",
        zorder=4,
    )
    ax.scatter(
        plot_df["abs_smd_ipw"],
        y,
        color="#2ca02c",
        marker="^",
        s=58,
        label="After IPW (trimmed)",
        zorder=5,
    )
    for idx in range(len(plot_df)):
        x_min = min(
            plot_df.loc[idx, "abs_smd_before"],
            plot_df.loc[idx, "abs_smd_1to5"],
            plot_df.loc[idx, "abs_smd_ipw"],
        )
        x_max = max(
            plot_df.loc[idx, "abs_smd_before"],
            plot_df.loc[idx, "abs_smd_1to5"],
            plot_df.loc[idx, "abs_smd_ipw"],
        )
        ax.plot([x_min, x_max], [idx, idx], color="#cccccc", linewidth=1.0, zorder=2)

    ax.axvline(threshold, color="#444444", linestyle="--", linewidth=1.3, label=f"|SMD| = {threshold}")
    ax.set_yticks(y)
    ax.set_yticklabels(plot_df["covariate"])
    ax.set_xlabel("Absolute Standardized Mean Difference (|SMD|)")
    ax.set_title("Covariate Balance: Before vs. 1:5 Matching vs. IPW", pad=28)
    ax.set_xlim(left=0)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=4, fontsize=8.5)
    fig.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path)
    plt.close(fig)
    logger.info("Saved Love plot to %s", output_path)


def plot_ps_overlap(
    df: pd.DataFrame,
    ps: pd.Series,
    matches_1to5: pd.DataFrame,
    treatment_col: str,
    weight_col: str,
    output_path: Path,
    logger: logging.Logger,
) -> None:
    """Save two-panel common-support propensity score overlap figure (before vs. 1:5 matched)."""
    ps_arr = ps.to_numpy(dtype=float)
    treat_arr = df[treatment_col].to_numpy(dtype=int)
    w_arr = df[weight_col].to_numpy(dtype=float)

    m_t = matches_1to5["treated_pos"].to_numpy(dtype=int)
    m_c = matches_1to5["control_pos"].to_numpy(dtype=int)
    w_pair = w_arr[m_t] * matches_1to5["pair_weight_share"].to_numpy(dtype=float)
    u_mt = np.unique(m_t)
    pct_matched = 100.0 * float(len(u_mt)) / float((treat_arr == 1).sum())

    max_ps = float(np.max(ps_arr))
    bins = np.linspace(0.0, min(1.0, max(0.35, max_ps * 1.05)), 28)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), dpi=150, sharey=True)

    axes[0].hist(
        ps_arr[treat_arr == 0],
        bins=bins,
        weights=w_arr[treat_arr == 0],
        density=True,
        alpha=0.45,
        color="#7f7f7f",
        label="Control (before)",
    )
    axes[0].hist(
        ps_arr[treat_arr == 1],
        bins=bins,
        weights=w_arr[treat_arr == 1],
        density=True,
        alpha=0.55,
        color="#1f77b4",
        label="Treated (before)",
    )
    axes[0].set_title("Before Matching (Survey-Weighted)")
    axes[0].set_xlabel("Propensity Score P(T=1 | X)")
    axes[0].set_ylabel("Density")
    axes[0].legend(frameon=False)
    axes[0].grid(alpha=0.3, linestyle=":")

    axes[1].hist(
        ps_arr[m_c],
        bins=bins,
        weights=w_pair,
        density=True,
        alpha=0.45,
        color="#7f7f7f",
        label="Matched Control (1:5 ATT weights)",
    )
    axes[1].hist(
        ps_arr[u_mt],
        bins=bins,
        weights=w_arr[u_mt],
        density=True,
        alpha=0.55,
        color="#1f77b4",
        label=f"Matched Treated ({pct_matched:.1f}%)",
    )
    axes[1].set_title("After 1:5 NN Matching with Caliper")
    axes[1].set_xlabel("Propensity Score P(T=1 | X)")
    axes[1].legend(frameon=False)
    axes[1].grid(alpha=0.3, linestyle=":")

    fig.suptitle("Propensity Score Common Support (São Paulo, Ages 25–64, VD3004 == 5)", y=1.02)
    fig.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, bbox_inches="tight")
    plt.close(fig)
    logger.info("Saved propensity score overlap figure to %s", output_path)


def main() -> None:
    """Entry point for Stage 4 propensity score matching, IPW, and AIPW script."""
    config = load_config()
    logger = setup_logging(config.get("logging", {}).get("level", "INFO"))
    seed = int(config["random_seed"])
    set_seed(seed)

    analysis_path = resolve_path(config["paths"]["clean_parquet"])
    tables_dir = resolve_path(config["paths"]["tables_dir"])
    figures_dir = resolve_path(config["paths"]["figures_dir"])
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    psm_cfg = config["psm"]
    caliper_mult = float(psm_cfg["caliper_sd_multiplier"])
    n_boot = int(psm_cfg["n_boot"])
    smd_thresh = float(psm_cfg["balance_smd_threshold"])

    weight_col = str(config["variables"]["survey_design"]["weight"])
    psu_col = str(config["variables"]["survey_design"]["psu"])

    df = pd.read_parquet(analysis_path)
    cov_cols = [c for c in CANDIDATE_COVARIATES if c in df.columns]
    logger.info("Loaded analysis sample (%d rows) with %d covariates.", len(df), len(cov_cols))

    att_df, balance_df, ps_point, coef_df, matches_1to5 = estimate_all_att_cluster_bootstrap(
        df=df,
        outcome_cols=OUTCOMES,
        treatment_col="treated",
        weight_col=weight_col,
        psu_col=psu_col,
        covariate_cols=cov_cols,
        caliper_sd_multiplier=caliper_mult,
        n_boot=n_boot,
        seed=seed,
        logger=logger,
    )

    coef_path = tables_dir / "ps_model_coefficients.csv"
    coef_df.to_csv(coef_path, index=False)
    logger.info("Saved PS logit coefficients to %s", coef_path)

    balance_path = tables_dir / "balance.csv"
    balance_df.to_csv(balance_path, index=False)
    logger.info("Saved balance table to %s", balance_path)

    att_path = tables_dir / "att_results.csv"
    att_df.to_csv(att_path, index=False)
    logger.info("Saved ATT results to %s", att_path)

    plot_love_plot(balance_df, smd_thresh, figures_dir / "love_plot.png", logger)
    plot_ps_overlap(
        df=df,
        ps=ps_point,
        matches_1to5=matches_1to5,
        treatment_col="treated",
        weight_col=weight_col,
        output_path=figures_dir / "ps_overlap.png",
        logger=logger,
    )


if __name__ == "__main__":
    main()
