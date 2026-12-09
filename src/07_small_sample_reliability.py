"""Empirical Bayes shrinkage analysis of SAEP 2026 course-level proficiency shares.

Purpose:
    Evaluate small-sample reliability of public SENAI-SP SAEP 2026 course
    rankings using a Beta-Binomial Empirical Bayes (EB) hierarchical model.
    Validates row-level proficiency counts, fits prior hyperparameters (alpha,
    beta) via maximum marginal likelihood, computes shrunk posterior means and
    95% credible intervals for the share of students at the "Avançado" level on
    the objective test (PO), compares raw vs. EB rankings, and generates
    results tables and a shrinkage forest plot.
Inputs:
    data/external/saep_2026_sp_courses.csv
Outputs:
    results/tables/saep_eb_shrinkage.csv
    results/figures/saep_eb_shrinkage.png
How to run:
    python src/07_small_sample_reliability.py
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
from scipy.optimize import minimize
from scipy.special import betaln
from scipy.stats import beta as beta_dist

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config, resolve_path, setup_logging

REQUIRED_COUNT_COLS = [
    "n_po",
    "po_below_basic",
    "po_basic",
    "po_adequate",
    "po_advanced",
]


def validate_saep_counts(df: pd.DataFrame) -> None:
    """Ensure proficiency level counts sum exactly to n_po for every course row."""
    missing_cols = [c for c in ["course"] + REQUIRED_COUNT_COLS if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns in SAEP CSV: {missing_cols}")

    level_sum = (
        df["po_below_basic"]
        + df["po_basic"]
        + df["po_adequate"]
        + df["po_advanced"]
    )
    mismatch = df.loc[level_sum != df["n_po"], ["course", "n_po"]]
    if not mismatch.empty:
        raise ValueError(
            "Proficiency count sum does not match n_po for rows:\n"
            + mismatch.to_string(index=False)
        )
    if (df["n_po"] <= 0).any() or (df["po_advanced"] < 0).any():
        raise ValueError("Invalid non-positive n_po or negative po_advanced counts.")


def fit_beta_binomial_mle(k: np.ndarray, n: np.ndarray) -> tuple[float, float, bool]:
    """Fit Beta-Binomial marginal MLE over (log alpha, log beta) using scipy.optimize.minimize."""
    def neg_log_lik(log_params: np.ndarray) -> float:
        alpha = float(np.exp(log_params[0]))
        beta_param = float(np.exp(log_params[1]))
        # Marginal Beta-Binomial log-likelihood up to the combinatorial constant sum(log C(n_i, k_i))
        ll = np.sum(betaln(k + alpha, n - k + beta_param) - betaln(alpha, beta_param))
        return float(-ll)

    res = minimize(
        neg_log_lik,
        x0=np.array([0.0, 0.0], dtype=float),
        method="L-BFGS-B",
        options={"ftol": 1e-12, "gtol": 1e-8},
    )
    alpha_hat = float(np.exp(res.x[0]))
    beta_hat = float(np.exp(res.x[1]))
    return alpha_hat, beta_hat, bool(res.success)


def compute_empirical_bayes_table(
    df: pd.DataFrame,
    logger: logging.Logger,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Compute raw shares, EB posterior means/95% CIs, and raw vs. posterior ranks."""
    validate_saep_counts(df)

    k = df["po_advanced"].to_numpy(dtype=float)
    n = df["n_po"].to_numpy(dtype=float)

    alpha_hat, beta_hat, converged = fit_beta_binomial_mle(k, n)
    if not converged:
        logger.warning("MLE optimization did not report standard convergence.")

    prior_strength = alpha_hat + beta_hat
    prior_mean = alpha_hat / prior_strength

    logger.info(
        "Beta-Binomial MLE | alpha=%.6f | beta=%.6f | prior_mean=%.6f | prior_strength=%.6f",
        alpha_hat,
        beta_hat,
        prior_mean,
        prior_strength,
    )

    raw_share = k / n
    post_alpha = k + alpha_hat
    post_beta = (n - k) + beta_hat
    post_mean = post_alpha / (post_alpha + post_beta)
    ci_low = beta_dist.ppf(0.025, post_alpha, post_beta)
    ci_high = beta_dist.ppf(0.975, post_alpha, post_beta)
    shrinkage_weight = n / (n + prior_strength)

    out = pd.DataFrame(
        {
            "course": df["course"],
            "n_po": df["n_po"].astype(int),
            "po_advanced": df["po_advanced"].astype(int),
            "raw_share": raw_share,
            "posterior_mean": post_mean,
            "ci_low": ci_low,
            "ci_high": ci_high,
            "shrinkage_amount": post_mean - raw_share,
            "data_weight": shrinkage_weight,
            "alpha_prior": alpha_hat,
            "beta_prior": beta_hat,
            "prior_mean": prior_mean,
            "prior_strength": prior_strength,
        }
    )

    # Rank 1 = highest Avançado share
    out["rank_raw"] = out["raw_share"].rank(ascending=False, method="min").astype(int)
    out["rank_posterior"] = out["posterior_mean"].rank(ascending=False, method="min").astype(int)
    out["rank_change"] = out["rank_raw"] - out["rank_posterior"]
    out = out.sort_values(["posterior_mean", "n_po"], ascending=[False, False]).reset_index(drop=True)

    meta = {
        "alpha": alpha_hat,
        "beta": beta_hat,
        "prior_mean": prior_mean,
        "prior_strength": prior_strength,
        "converged": converged,
        "n_courses": len(out),
    }
    return out, meta


def plot_eb_shrinkage(
    eb_df: pd.DataFrame,
    prior_mean: float,
    output_path: Path,
    logger: logging.Logger,
) -> None:
    """Plot raw vs. Empirical Bayes posterior mean (with 95% credible intervals), sorted by posterior."""
    plot_df = eb_df.sort_values("posterior_mean", ascending=True).reset_index(drop=True)
    y = np.arange(len(plot_df))

    # Scale marker sizes monotonically with sqrt(n_po) so small and large courses remain legible
    n_vals = plot_df["n_po"].to_numpy(dtype=float)
    marker_sizes = 25.0 + 185.0 * (np.sqrt(n_vals) / np.sqrt(n_vals.max()))

    fig, ax = plt.subplots(figsize=(10.0, 9.5), dpi=150)

    # 95% posterior credible intervals
    xerr_low = plot_df["posterior_mean"] - plot_df["ci_low"]
    xerr_high = plot_df["ci_high"] - plot_df["posterior_mean"]
    ax.errorbar(
        plot_df["posterior_mean"],
        y,
        xerr=[xerr_low, xerr_high],
        fmt="none",
        ecolor="#6baed6",
        elinewidth=1.6,
        capsize=2.5,
        alpha=0.9,
        zorder=2,
        label="95% posterior credible interval",
    )

    # Shrinkage arrows/lines from raw to posterior
    for idx in range(len(plot_df)):
        ax.plot(
            [plot_df.loc[idx, "raw_share"], plot_df.loc[idx, "posterior_mean"]],
            [idx, idx],
            color="#cccccc",
            linewidth=1.0,
            zorder=1,
        )

    ax.scatter(
        plot_df["raw_share"],
        y,
        s=marker_sizes,
        color="#d62728",
        alpha=0.85,
        edgecolors="white",
        linewidths=0.6,
        zorder=3,
        label="Raw share (po_advanced / n_po)",
    )
    ax.scatter(
        plot_df["posterior_mean"],
        y,
        s=marker_sizes,
        color="#1f77b4",
        alpha=0.95,
        edgecolors="white",
        linewidths=0.6,
        zorder=4,
        label="Empirical Bayes posterior mean",
    )

    ax.axvline(
        prior_mean,
        color="#2ca02c",
        linestyle="--",
        linewidth=1.3,
        label=f"Beta prior mean ({prior_mean:.3f})",
    )

    labels = [
        f"{row['course']} (n={int(row['n_po'])})"
        for _, row in plot_df.iterrows()
    ]
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.5)
    ax.set_xlabel('Share of Students at "Avançado" Level (Objective Test)')
    ax.set_title(
        "SAEP 2026 SENAI-SP Course Rankings: Raw vs. Empirical Bayes Posterior\n"
        "(Point size proportional to $\\sqrt{n}$; sorted by posterior mean)",
        pad=44,
    )
    ax.set_xlim(-0.02, 1.03)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.005), ncol=2, fontsize=8.5)
    fig.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path)
    plt.close(fig)
    logger.info("Saved Empirical Bayes shrinkage figure to %s", output_path)


def main() -> None:
    """Entry point for SAEP 2026 Empirical Bayes course reliability extension."""
    config = load_config()
    logger = setup_logging(config.get("logging", {}).get("level", "INFO"))

    input_csv = resolve_path("data/external/saep_2026_sp_courses.csv")
    tables_dir = resolve_path(config["paths"]["tables_dir"])
    figures_dir = resolve_path(config["paths"]["figures_dir"])

    df = pd.read_csv(input_csv)
    logger.info("Loaded %d courses from %s", len(df), input_csv)

    eb_df, meta = compute_empirical_bayes_table(df, logger)

    out_csv = tables_dir / "saep_eb_shrinkage.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    eb_df.to_csv(out_csv, index=False)
    logger.info("Saved Empirical Bayes shrinkage table to %s", out_csv)

    swapped = eb_df[eb_df["rank_change"] != 0][
        ["course", "n_po", "raw_share", "posterior_mean", "rank_raw", "rank_posterior", "rank_change"]
    ]
    logger.info("Courses with rank changes (%d):\n%s", len(swapped), swapped.to_string(index=False))

    plot_eb_shrinkage(
        eb_df,
        prior_mean=float(meta["prior_mean"]),
        output_path=figures_dir / "saep_eb_shrinkage.png",
        logger=logger,
    )


if __name__ == "__main__":
    main()
