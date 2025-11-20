"""Pipeline orchestration for the Observa dataset."""
from __future__ import annotations

import logging
from dataclasses import dataclass

from src.settings import Settings

from .extract import read_projects_csv
from .load import save_clean_projects, save_funding_summary, write_metadata
from .transform import build_funding_summary, transform_projects

logger = logging.getLogger(__name__)


@dataclass
class ETLPipeline:
    """Orchestrates the extract-transform-load flow."""

    settings: Settings

    def run(self) -> None:
        logger.info("Starting ETL pipeline")
        raw_df = read_projects_csv(self.settings.paths.raw_dataset)
        logger.info("Loaded %s raw rows", len(raw_df))

        clean_df = transform_projects(raw_df)
        summary_df = build_funding_summary(clean_df)

        save_clean_projects(
            clean_df,
            csv_path=self.settings.outputs.clean_projects_csv,
            parquet_path=self.settings.outputs.clean_projects_parquet,
        )
        save_funding_summary(summary_df, csv_path=self.settings.outputs.funding_summary_csv)

        write_metadata(
            metadata_path=self.settings.paths.metadata_file,
            clean_rows=len(clean_df),
            summary_rows=len(summary_df),
        )
        logger.info("ETL pipeline completed successfully")
