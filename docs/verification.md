# Verification — template_autoscientists

Run these checks from a clean checkout at the repository root. The project
uses Python 3.14/3.15 via `uv`; the lock resolves the reviewed
`research-project-template==5.3.0` wheel.

```bash
# 1. Test suite with the repository's coverage gate (no mocks; live Ollama opt-in)
uv run --extra dev pytest tests/ -m "not requires_ollama" \
  --cov=src --cov-branch --cov-fail-under=90

# 2. Version consistency across pyproject, package __version__,
#    CITATION.cff, and CHANGELOG.md
uv run python scripts/check_versioning.py

# 3. Manuscript validation, offline render, and manifest check
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --check
```

`run.sh` runs the same sequence. The test suite lives under `tests/` (17 test
files across `tests/`, `tests/agents/`, `tests/analysis/`,
`tests/figures/`, and `tests/search/`, plus `tests/test_layout.py` and
`tests/test_hermes_live.py`).

| Surface | Verified by | Expected result |
| --- | --- | --- |
| Tests | pytest command above | all non-Ollama tests pass; `src/` branch coverage ≥ 90% |
| Versioning | `scripts/check_versioning.py` | `2.0.0` consistent in pyproject, `template_autoscientists.__version__`, CITATION.cff, CHANGELOG.md |
| Manuscript sources | `scripts/render_manuscript.py` validation | 9 ordered sections listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Manuscript render | render then `--check` | deterministic manifest in `output/manuscript/`; sources and outputs match digests |
| Compliance | `check_compliance.py --root .` from `template_docxology_public` | all required checks pass |

The canonical PDF build remains `docs/manuscript-build.md` (pinned
`docxology/template` at `87704fe`); the offline renderer writes only to the
ignored `output/manuscript/` directory and never replaces tracked release
outputs.
