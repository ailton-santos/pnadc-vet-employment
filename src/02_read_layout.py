"""Parse IBGE SAS input layout, search variable dictionary, and build Parquet subset.

Purpose:
    Parse the SAS-style fixed-width input layout (input_*.txt), provide a keyword
    search helper over the official IBGE .xls dictionary so variable codes can be
    verified before modeling, and stream-read the >1 GB microdata file in chunks
    while filtering early by UF and age range.
Inputs:
    config/config.yaml (paths, population_filter, reading, variables)
    data/raw/PNADC_2025_trimestre2_20260619.zip
    data/raw/input_PNADC_trimestre2_20260619.txt
    data/raw/dicionario_PNADC_microdados_trimestre2_20260619.xls
Outputs:
    data/processed/pnadc_2025_q2_subset.parquet
How to run:
    python src/02_read_layout.py
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import pandas as pd


def parse_sas_layout(layout_path: Path) -> pd.DataFrame:
    """Parse SAS '@' column specs into a table of (variable, start, width, is_string)."""
    raise NotImplementedError("Implemented in Stage 2.")


def search_dictionary(dictionary_path: Path, keywords: list[str]) -> pd.DataFrame:
    """Search the official IBGE .xls dictionary for keywords to verify variable codes."""
    raise NotImplementedError("Implemented in Stage 2.")


def read_microdata_subset(
    zip_path: Path,
    layout_df: pd.DataFrame,
    selected_columns: list[str],
    config: dict[str, Any],
    logger: logging.Logger,
) -> pd.DataFrame:
    """Read fixed-width microdata in chunks, keeping only configured columns and filters."""
    raise NotImplementedError("Implemented in Stage 2.")


def main() -> None:
    """Entry point for Stage 2 layout parsing and subsetting script."""
    raise NotImplementedError("Implemented in Stage 2.")


if __name__ == "__main__":
    main()
