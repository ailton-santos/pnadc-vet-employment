"""Download official IBGE PNAD Contínua 2025 Q2 microdata and documentation.

Purpose:
    Stream raw microdata archive, SAS layout, variable dictionary, and deflator
    from the official IBGE FTP server to data/raw/, skipping existing files and
    verifying archive integrity.
Inputs:
    config/config.yaml (download.base_url, download.files, paths.raw_dir)
Outputs:
    data/raw/PNADC_2025_trimestre2_20260619.zip
    data/raw/dicionario_PNADC_microdados_trimestre2_20260619.xls
    data/raw/input_PNADC_trimestre2_20260619.txt
    data/raw/deflator_PNADC_2025_trimestre2.xls
How to run:
    python src/01_download.py
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any


def stream_download(url: str, destination: Path, logger: logging.Logger) -> Path:
    """Stream a remote file to disk in chunks so large archives do not exhaust memory."""
    raise NotImplementedError("Implemented in Stage 2.")


def verify_zip_archive(zip_path: Path, logger: logging.Logger) -> list[str]:
    """Verify the downloaded ZIP archive opens cleanly and return its member names."""
    raise NotImplementedError("Implemented in Stage 2.")


def run_download(config: dict[str, Any], logger: logging.Logger) -> None:
    """Orchestrate downloading all configured IBGE files and verifying the data ZIP."""
    raise NotImplementedError("Implemented in Stage 2.")


def main() -> None:
    """Entry point for Stage 2 download script."""
    raise NotImplementedError("Implemented in Stage 2.")


if __name__ == "__main__":
    main()
