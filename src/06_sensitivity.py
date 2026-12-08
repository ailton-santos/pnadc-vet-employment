"""Run robustness checks and unobserved confounding sensitivity analysis.

Purpose:
    Evaluate stability of the ATT estimate across alternative matching calipers
    (0.1, 0.05), 1:3 matching, Inverse Probability Weighting (IPW), and formal
    sensitivity analysis to unobserved confounding (Rosenbaum bounds or E-value).
Inputs:
    config/config.yaml
    data/processed/pnadc_2025_q2_clean.parquet
Outputs:
    results/tables/sensitivity_summary.csv
How to run:
    python src/06_sensitivity.py
"""

from __future__ import annotations

import logging
from typing import Any

import pandas as pd


def estimate_ipw_att(
    df: pd.DataFrame,
    outcome_col: str,
    treatment_col: str,
    ps: pd.Series,
    n_boot: int,
    seed: int,
) -> dict[str, float]:
    """Estimate ATT via Inverse Probability Weighting with bootstrap 95% CI."""
    raise NotImplementedError("Implemented in Stage 5.")


def compute_unobserved_confounding_sensitivity(
    matched_df: pd.DataFrame,
    outcome_col: str,
    treatment_col: str,
) -> dict[str, Any]:
    """Compute sensitivity metrics (Rosenbaum bounds / E-value) for hidden bias."""
    raise NotImplementedError("Implemented in Stage 5.")


def main() -> None:
    """Entry point for Stage 5 robustness and sensitivity analysis script."""
    raise NotImplementedError("Implemented in Stage 5.")


if __name__ == "__main__":
    main()
