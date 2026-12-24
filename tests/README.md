# `tests/`

No-mocks test suite for the coordination core.

**Contents.** Tests mirror the `src/template_autoscientists/` package layout: `agents/`, `analysis/`, `figures/`, and `search/`. `test_hermes_live.py` is the opt-in installed-model acceptance check.

**Contract.** Run: `uv run --extra dev pytest tests/ -m "not requires_ollama" --cov=src --cov-branch --cov-fail-under=90`.

See the project [`../AGENTS.md`](../AGENTS.md).
