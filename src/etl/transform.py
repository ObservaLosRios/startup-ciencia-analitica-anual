"""Data transformation logic for the Observa dataset."""
from __future__ import annotations

import logging
from typing import Iterable

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

COLUMN_RENAMES = {
    "Año": "year",
    "Código": "project_code",
    "Título del Proyecto": "project_title",
    "Plazo (meses)": "duration_months",
    "M$ Solicitado ANID": "amount_mclp",
    "Fuente de financiamiento": "funding_source",
}
EXPECTED_COLUMNS = list(COLUMN_RENAMES.values())
VALID_YEAR_MIN = 2021
VALID_YEAR_MAX = 2025


def _strip_string(value: object) -> str:
    if isinstance(value, str):
        return value.strip()
    return "" if value is None or (isinstance(value, float) and np.isnan(value)) else str(value)


def _parse_amount_mclp(value: object) -> float:
    text = _strip_string(value)
    if text == "":
        return float("nan")
    digits_only = text.replace(".", "").replace(",", "")
    try:
        return float(digits_only)
    except ValueError as exc:  # pragma: no cover - defensive branch
        raise ValueError(f"Could not parse amount from value '{value}'") from exc


def _normalize_funding_source(value: object) -> str:
    text = _strip_string(value)
    if text in {"", "N/A", "NA", "None", "null"}:
        return "Unknown"
    return text


def _validate_unique(df: pd.DataFrame, column: str) -> None:
    duplicates = df[column].duplicated(keep=False)
    if duplicates.any():
        repeated = df.loc[duplicates, column].unique()
        raise ValueError(f"Column '{column}' contains duplicates: {repeated.tolist()}")


def _validate_year_range(years: Iterable[int]) -> None:
    invalid = [year for year in years if year < VALID_YEAR_MIN or year > VALID_YEAR_MAX]
    if invalid:
        raise ValueError(f"Found years outside valid range {VALID_YEAR_MIN}-{VALID_YEAR_MAX}: {invalid}")


def _validate_positive(series: pd.Series, column: str) -> None:
    if (series <= 0).any():
        raise ValueError(f"Column '{column}' must be positive")


def transform_projects(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Clean and validate the raw dataset."""

    logger.info("Renaming columns and dropping extraneous fields")
    df = raw_df.rename(columns=COLUMN_RENAMES)
    df = df[EXPECTED_COLUMNS]

    logger.info("Casting data types")
    df["year"] = pd.to_numeric(df["year"], errors="raise").astype(int)
    df["duration_months"] = pd.to_numeric(df["duration_months"], errors="raise").astype(int)
    df["amount_mclp"] = df["amount_mclp"].apply(_parse_amount_mclp)
    df["project_code"] = df["project_code"].map(_strip_string)
    df["project_title"] = df["project_title"].map(_strip_string)
    df["funding_source"] = df["funding_source"].map(_normalize_funding_source)

    logger.info("Validating business rules")
    _validate_unique(df, "project_code")
    _validate_year_range(df["year"].tolist())
    _validate_positive(df["duration_months"], "duration_months")
    _validate_positive(df["amount_mclp"], "amount_mclp")

    return df


def build_funding_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate total amount and project counts by year + funding source."""

    summary = (
        df.groupby(["year", "funding_source"], as_index=False)
        .agg(total_amount_mclp=("amount_mclp", "sum"), project_count=("project_code", "count"))
        .sort_values(["year", "funding_source"], ignore_index=True)
    )
    return summary
