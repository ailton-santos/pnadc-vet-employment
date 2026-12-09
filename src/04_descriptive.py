"""Generate survey-weighted descriptive statistics and publication-style figure.

Purpose:
    Compute survey-weighted (V1028) means and standard deviations by treatment
    group across baseline covariates and labour-market outcomes, along with
    unadjusted weighted differences (Treated - Control).
Inputs:
    config/config.yaml
    data/processed/analysis_sample.parquet
Outputs:
    results/tables/descriptives.csv
    results/figures/descriptive_outcomes.png
How to run:
    python src/04_descriptive.py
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

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config, resolve_path, setup_logging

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

OUTCOME_COLUMNS = ["employed", "formal", "formal_strict"]


def _weighted_mean_sd(values: np.ndarray, weights: np.ndarray) -> tuple[float, float]:
    """Compute weighted mean and weighted population SD using positive survey weights."""
    w_sum = float(np.sum(weights))
    mean = float(np.sum(weights * values) / w_sum)
    var = float(np.sum(weights * (values - mean) ** 2) / w_sum)
    return mean, float(np.sqrt(max(var, 0.0)))


def compute_weighted_descriptives(
    df: pd.DataFrame,
    treatment_col: str,
    weight_col: str,
    variables: list[str],
) -> pd.DataFrame:
    """Compute survey-weighted summary statistics stratified by treatment status."""
    treated_df = df[df[treatment_col] == 1]
    control_df = df[df[treatment_col] == 0]

    w_t = treated_df[weight_col].to_numpy(dtype=float)
    w_c = control_df[weight_col].to_numpy(dtype=float)

    rows: list[dict[str, Any]] = []
    for var in variables:
        x_t = treated_df[var].to_numpy(dtype=float)
        x_c = control_df[var].to_numpy(dtype=float)
        mean_t, sd_t = _weighted_mean_sd(x_t, w_t)
        mean_c, sd_c = _weighted_mean_sd(x_c, w_c)
        rows.append(
            {
                "variable": var,
                "group_type": "outcome" if var in OUTCOME_COLUMNS else "covariate",
                "n_treated_unweighted": int(len(treated_df)),
                "n_control_unweighted": int(len(control_df)),
                "n_treated_weighted": float(np.sum(w_t)),
                "n_control_weighted": float(np.sum(w_c)),
                "mean_treated": mean_t,
                "sd_treated": sd_t,
                "mean_control": mean_c,
                "sd_control": sd_c,
                "diff_treated_minus_control": mean_t - mean_c,
            }
        )

    return pd.DataFrame(rows)


def plot_descriptive_summary(
    summary_df: pd.DataFrame,
    output_path: Path,
    logger: logging.Logger,
) -> None:
    """Save a publication-style descriptive figure comparing weighted outcomes by group."""
    outcomes_df = summary_df[summary_df["group_type"] == "outcome"].copy()
    labels_map = {
        "employed": "Employed\n(VD4002 == 1)",
        "formal": "Formal\n(VD4009 in {1,3,5,7})",
        "formal_strict": "Formal Strict\n(VD4009 in {1,3,5})",
    }
    labels = [labels_map.get(v, v) for v in outcomes_df["variable"]]
    x = np.arange(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=150)
    bars_t = ax.bar(
        x - width / 2,
        outcomes_df["mean_treated"] * 100.0,
        width,
        label="Treated (Tech. Course Completed)",
        color="#1f77b4",
    )
    bars_c = ax.bar(
        x + width / 2,
        outcomes_df["mean_control"] * 100.0,
        width,
        label="Control (Never Attended Tech.)",
        color="#7f7f7f",
    )

    for bars in (bars_t, bars_c):
        for b in bars:
            h = b.get_height()
            ax.annotate(
                f"{h:.1f}%",
                xy=(b.get_x() + b.get_width() / 2, h),
                xytext=(0, 3),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8.5,
            )

    ax.set_ylabel("Weighted Share (%)")
    ax.set_title("Survey-Weighted Outcomes by Technical Course Completion\n(São Paulo, Ages 25–64, Secondary Complete)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(frameon=False)
    fig.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path)
    plt.close(fig)
    logger.info("Saved descriptive figure to %s", output_path)


def main() -> None:
    """Entry point for Stage 4 descriptive analysis script."""
    config = load_config()
    logger = setup_logging(config.get("logging", {}).get("level", "INFO"))

    analysis_path = resolve_path(config["paths"]["clean_parquet"])
    tables_dir = resolve_path(config["paths"]["tables_dir"])
    figures_dir = resolve_path(config["paths"]["figures_dir"])
    weight_col = str(config["variables"]["survey_design"]["weight"])

    df = pd.read_parquet(analysis_path)
    logger.info("Loaded analysis sample (%d rows) from %s", len(df), analysis_path)

    cov_cols = [c for c in CANDIDATE_COVARIATES if c in df.columns]
    variables = OUTCOME_COLUMNS + cov_cols

    summary_df = compute_weighted_descriptives(
        df=df,
        treatment_col="treated",
        weight_col=weight_col,
        variables=variables,
    )

    tables_dir.mkdir(parents=True, exist_ok=True)
    out_csv = tables_dir / "descriptives.csv"
    summary_df.to_csv(out_csv, index=False)
    logger.info("Saved weighted descriptives table to %s", out_csv)

    plot_descriptive_summary(summary_df, figures_dir / "descriptive_outcomes.png", logger)


if __name__ == "__main__":
    main()
