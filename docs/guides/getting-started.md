# Getting started

`template_autoscientists` is a deterministic, ablatable reference
implementation of the five AutoScientists coordination mechanisms: shared
champion/experiment-log state, dead-end registry, effect-size ranking,
noise-band confirmation, and stagnation-driven team reorganization.

## Setup

Use Python 3.14 or 3.15. The lock resolves
`research-project-template==5.3.0` from the reviewed release wheel, so the
checkout installs without a monorepo parent:

```bash
uv sync --extra dev --python 3.14
```

## Deterministic examples

```bash
uv run python scripts/run_search_comparison.py --mode core
uv run python scripts/run_ablation.py
```

Outputs land under `output/data/` and `output/figures/`.

## Local checks

```bash
uv run --extra dev pytest tests/ -m "not requires_ollama" \
  --cov=src --cov-branch --cov-fail-under=90
uv run python scripts/check_versioning.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --check
```

See [../verification.md](../verification.md) for expected results,
[../quickstart.md](../quickstart.md) for the runnable examples, and
[../architecture.md](../architecture.md) for the module design.
