"""Loading utilities for persisting ETL outputs."""
from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def save_clean_projects(df: pd.DataFrame, csv_path: Path, parquet_path: Path) -> None:
    logger.info("Writing clean projects to %s and %s", csv_path, parquet_path)
    _ensure_parent(csv_path)
    _ensure_parent(parquet_path)
    df.to_csv(csv_path, index=False)
    df.to_parquet(parquet_path, index=False)


def save_funding_summary(df: pd.DataFrame, csv_path: Path) -> None:
    logger.info("Writing funding summary to %s", csv_path)
    _ensure_parent(csv_path)
    df.to_csv(csv_path, index=False)


def write_metadata(metadata_path: Path, *, clean_rows: int, summary_rows: int) -> None:
    logger.info("Persisting metadata to %s", metadata_path)
    _ensure_parent(metadata_path)
    metadata = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "clean_projects_rows": clean_rows,
        "funding_summary_rows": summary_rows,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
