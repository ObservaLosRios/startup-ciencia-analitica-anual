"""Tests for transformation logic."""
from __future__ import annotations

import pandas as pd

from src.etl.transform import build_funding_summary, transform_projects


def _build_sample_raw() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "Año": "2024",
                "Código": "SUC240001 ",
                "Título del Proyecto": " Sample title ",
                "Plazo (meses)": "12",
                "M$ Solicitado ANID": "129,994",
                "Fuente de financiamiento": "FICYT",
                "extra": "ignored",
            },
            {
                "Año": "2024",
                "Código": "SUC240002",
                "Título del Proyecto": "Another",
                "Plazo (meses)": "10",
                "M$ Solicitado ANID": "120,500",
                "Fuente de financiamiento": "N/A",
                "extra": "ignored",
            },
        ]
    )


def test_transform_projects_normalizes_schema():
    clean = transform_projects(_build_sample_raw())

    assert list(clean.columns) == [
        "year",
        "project_code",
        "project_title",
        "duration_months",
        "amount_mclp",
        "funding_source",
    ]
    assert clean.loc[0, "project_code"] == "SUC240001"
    assert clean.loc[1, "funding_source"] == "Unknown"
    assert clean.loc[0, "amount_mclp"] == 129994.0


def test_build_funding_summary_groups_and_counts():
    clean = transform_projects(_build_sample_raw())
    summary = build_funding_summary(clean)

    assert summary.loc[0, "project_count"] == 1
    assert summary["total_amount_mclp"].sum() == clean["amount_mclp"].sum()
