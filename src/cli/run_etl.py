"""CLI entrypoint for running the ETL pipeline."""
from __future__ import annotations

import argparse
import logging
from pathlib import Path

from src.etl.pipeline import ETLPipeline
from src.settings import load_settings


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Observa Startup Ciencia ETL pipeline")
    parser.add_argument(
        "--config",
        type=Path,
        default=None,
        help="Path to the YAML configuration file (defaults to config/settings.yaml)",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Logging verbosity",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    logging.basicConfig(level=getattr(logging, args.log_level), format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    logging.getLogger("py4j").setLevel(logging.WARNING)

    settings = load_settings(args.config)
    pipeline = ETLPipeline(settings)
    pipeline.run()


if __name__ == "__main__":
    main()
