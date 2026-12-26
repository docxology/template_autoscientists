#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

uv run --extra dev pytest tests/ -m "not requires_ollama" \
  --cov=src --cov-branch --cov-fail-under=90
uv run python scripts/check_versioning.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --check
