"""Download official IBGE PNAD Contínua 2025 Q2 microdata and documentation.

Purpose:
    Stream raw microdata archive, SAS layout, variable dictionary, and deflator
    from the official IBGE FTP server to data/raw/, skipping files that already
    exist and verifying ZIP archive integrity.
Inputs:
    config/config.yaml (download.base_url, download.files, paths.raw_dir, logging.level)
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
import sys
import zipfile
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests

# Ensure repo root is importable when executed directly as `python src/01_download.py`
if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config, resolve_path, setup_logging

CHUNK_SIZE_BYTES = 1024 * 1024  # 1 MiB chunks keep memory flat for >1 GB downloads
LOG_EVERY_BYTES = 25 * 1024 * 1024  # Log progress every 25 MiB to avoid noisy logs


def _format_size(num_bytes: int) -> str:
    """Format byte count as a human-readable MiB/GiB string for logs."""
    mib = num_bytes / (1024 * 1024)
    if mib >= 1024:
        return f"{mib / 1024:.2f} GiB ({num_bytes:,} bytes)"
    return f"{mib:.2f} MiB ({num_bytes:,} bytes)"


def stream_download(url: str, destination: Path, logger: logging.Logger) -> Path:
    """Stream a remote file to disk in chunks so large archives do not exhaust memory.

    Skips download if destination already exists and is non-empty. Writes to a
    temporary `.part` file first so interrupted transfers are never mistaken for
    complete files on subsequent runs.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)

    if destination.exists() and destination.stat().st_size > 0:
        existing_size = destination.stat().st_size
        logger.info("Skipping existing file: %s (%s)", destination, _format_size(existing_size))
        return destination

    temp_path = destination.with_suffix(destination.suffix + ".part")
    logger.info("Downloading %s -> %s", url, destination)

    with requests.get(url, stream=True, timeout=60) as response:
        response.raise_for_status()
        total_header = response.headers.get("Content-Length")
        total_bytes = int(total_header) if total_header and total_header.isdigit() else None
        if total_bytes is not None:
            logger.info("Expected remote size: %s", _format_size(total_bytes))

        downloaded = 0
        next_log_threshold = LOG_EVERY_BYTES

        with temp_path.open("wb") as out_handle:
            for chunk in response.iter_content(chunk_size=CHUNK_SIZE_BYTES):
                if not chunk:
                    continue
                out_handle.write(chunk)
                downloaded += len(chunk)
                if downloaded >= next_log_threshold:
                    if total_bytes:
                        pct = 100.0 * downloaded / total_bytes
                        logger.info(
                            "Progress [%s]: %s (%.1f%%)",
                            destination.name,
                            _format_size(downloaded),
                            pct,
                        )
                    else:
                        logger.info(
                            "Progress [%s]: %s",
                            destination.name,
                            _format_size(downloaded),
                        )
                    next_log_threshold += LOG_EVERY_BYTES

    temp_path.replace(destination)
    logger.info("Completed download: %s (%s)", destination, _format_size(downloaded))
    return destination


def verify_zip_archive(zip_path: Path, logger: logging.Logger) -> list[str]:
    """Verify the downloaded ZIP archive opens cleanly and return its member names."""
    if not zip_path.exists():
        raise FileNotFoundError(f"ZIP archive not found at {zip_path}")

    with zipfile.ZipFile(zip_path, mode="r") as archive:
        infos = archive.infolist()
        if not infos:
            raise zipfile.BadZipFile(f"ZIP archive is empty: {zip_path}")
        corrupt_member = archive.testzip()
        if corrupt_member is not None:
            raise zipfile.BadZipFile(f"Corrupted member '{corrupt_member}' in {zip_path}")

        members: list[str] = []
        for info in infos:
            members.append(info.filename)
            logger.info(
                "ZIP member verified: %s | compressed=%s | uncompressed=%s",
                info.filename,
                _format_size(info.compress_size),
                _format_size(info.file_size),
            )
    return members


def run_download(config: dict[str, Any], logger: logging.Logger) -> None:
    """Orchestrate downloading all configured IBGE files and verifying the data ZIP."""
    download_cfg = config["download"]
    base_url: str = download_cfg["base_url"]
    if not base_url.endswith("/"):
        base_url += "/"

    for entry in download_cfg["files"]:
        remote_url = urljoin(base_url, entry["remote_path"])
        local_path = resolve_path(entry["local_path"])
        stream_download(remote_url, local_path, logger)

    zip_path = resolve_path(config["paths"]["data_zip"])
    verify_zip_archive(zip_path, logger)


def main() -> None:
    """Entry point for Stage 2 download script."""
    config = load_config()
    logger = setup_logging(config.get("logging", {}).get("level", "INFO"))
    logger.info("Starting Stage 2 download pipeline.")
    run_download(config, logger)
    logger.info("Stage 2 download pipeline finished successfully.")


if __name__ == "__main__":
    main()
