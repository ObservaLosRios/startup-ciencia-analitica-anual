"""Data extraction helpers."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def read_projects_csv(csv_path: Path) -> pd.DataFrame:
    """Load the raw Observa dataset as a pandas DataFrame."""

    if not csv_path.exists():
        raise FileNotFoundError(f"Raw dataset not found at {csv_path}")

    df = pd.read_csv(csv_path)
    return df
