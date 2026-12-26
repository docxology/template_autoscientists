# Testing

Tests live under `tests/` and run with the project's `dev` extra and its
coverage gate:

```bash
uv run --extra dev pytest tests/ -m "not requires_ollama" \
  --cov=src --cov-branch --cov-fail-under=90
```

pytest configuration in `pyproject.toml` sets `pythonpath = [".", "src"]`,
`addopts = "-v --tb=short --strict-markers -m 'not requires_ollama'"`, and
the markers used across the suite (`requires_ollama`, `requires_docker`,
`network`, `slow`, `bench`, `benchmark`, `performance`, `long_running`,
`private_project`, `external_fixture`).

| Area | Test files |
| --- | --- |
| Agents and live custody/domain | `tests/agents/test_agents.py`, `test_hermes_proposer.py`, `test_live_custody.py`, `test_live_domain.py` |
| Analysis core | `tests/analysis/test_confirmation.py`, `test_objective.py`, `test_state.py`, `test_transcript.py` |
| Figures | `tests/figures/test_figures.py` |
| Search, ranking, ablation, manuscript numbers | `tests/search/test_dead_ends.py`, `test_live_comparison.py`, `test_manuscript_numbers.py`, `test_ranking.py`, `test_search.py`, `test_stagnation.py` |
| Layout and live Hermes seam | `tests/test_layout.py`, `tests/test_hermes_live.py` |

The no-mocks policy is absolute: tests use real deterministic objects, real
files, and real loopback HTTP transport. Actual installed-Ollama acceptance is
opt-in via `-m requires_ollama`.

CI in `.github/workflows/ci.yml` runs the same pytest/coverage gate on Python
3.14 via pinned-SHA actions and then runs the version check and manuscript
validate/render/check steps.
