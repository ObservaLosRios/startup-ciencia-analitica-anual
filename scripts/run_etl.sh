#!/usr/bin/env zsh
set -euo pipefail
python -m src.cli.run_etl "$@"
