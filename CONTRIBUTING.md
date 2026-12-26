# Contributing to template_autoscientists

1. Read [AGENTS.md](AGENTS.md), [docs/README.md](docs/README.md), and
   [docs/repository-standard.md](docs/repository-standard.md). Keep the
   no-mocks policy from [docs/testing_philosophy.md](docs/testing_philosophy.md).
2. Create a focused branch from `main`.
3. Keep `src/template_autoscientists/`, scripts, docs, manuscript, tests, and
   `CHANGELOG.md` in sync. Do not commit machine-local absolute paths or
   secrets; never force-push, move tags, or bypass failing gates.
4. Run the local checks in [docs/verification.md](docs/verification.md):

   ```bash
   uv run --extra dev pytest tests/ -m "not requires_ollama" \
     --cov=src --cov-branch --cov-fail-under=90
   uv run python scripts/check_versioning.py
   uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
   uv run python scripts/render_manuscript.py --root . --check
   ```

5. Open a pull request with problem, change, and validation evidence. Required
   CI checks must pass; do not bypass gates. Live Ollama tests are opt-in and
   separate from the default deterministic suite.
