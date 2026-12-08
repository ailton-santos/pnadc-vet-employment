"""Generate survey-weighted descriptive statistics and publication-style figure.

Purpose:
    Compute survey-weighted means, proportions, and group comparisons by technical
    secondary education status across baseline covariates and outcomes.
Inputs:
    config/config.yaml
    data/processed/pnadc_2025_q2_clean.parquet
Outputs:
    results/tables/descriptive_by_treatment.csv
    results/figures/descriptive_outcomes.png
How to run:
    python src/04_descriptive.py
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import pandas as pd


def compute_weighted_descriptives(
    df: pd.DataFrame,
    treatment_col: str,
    weight_col: str,
    variables: list[str],
) -> pd.DataFrame:
    """Compute survey-weighted summary statistics stratified by treatment status."""
    raise NotImplementedError("Implemented in Stage 4.")


def plot_descriptive_summary(
    summary_df: pd.DataFrame,
    output_path: Path,
    logger: logging.Logger,
) -> None:
    """Save a publication-style descriptive figure comparing treatment and control groups."""
    raise NotImplementedError("Implemented in Stage 4.")


def main() -> None:
    """Entry point for Stage 4 descriptive analysis script."""
    raise NotImplementedError("Implemented in Stage 4.")


if __name__ == "__main__":
    main()
