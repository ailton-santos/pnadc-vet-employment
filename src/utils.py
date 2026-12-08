"""Shared utilities for configuration, logging, paths, and reproducibility.

Purpose:
    Centralize deterministic seed setup, YAML config loading, project-root path
    resolution, and structured logging across all pipeline scripts.
Inputs:
    config/config.yaml
Outputs:
    Helper functions imported by src/01_*.py through src/06_*.py.
How to run:
    Imported as a module (not executed directly).
"""

from __future__ import annotations

import logging
import random
from pathlib import Path
from typing import Any

import numpy as np
import yaml


def get_project_root() -> Path:
    """Return the repository root directory so scripts run consistently from root."""
    return Path(__file__).resolve().parent.parent


def resolve_path(relative_or_absolute: str | Path, root: Path | None = None) -> Path:
    """Resolve a configured path relative to the repository root."""
    base = root if root is not None else get_project_root()
    path = Path(relative_or_absolute)
    return path if path.is_absolute() else base / path


def load_config(config_path: str | Path = "config/config.yaml") -> dict[str, Any]:
    """Load YAML configuration so all paths, filters, and hyperparameters stay externalized."""
    resolved = resolve_path(config_path)
    with resolved.open("r", encoding="utf-8") as handle:
        config: dict[str, Any] = yaml.safe_load(handle)
    return config


def setup_logging(level: str = "INFO") -> logging.Logger:
    """Configure consistent timestamped logging instead of bare print statements."""
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    return logging.getLogger("pnadc_vet")


def set_seed(seed: int) -> None:
    """Fix pseudo-random seeds so matching and bootstrap inference are reproducible."""
    random.seed(seed)
    np.random.seed(seed)
