---
name: template-autoscientists
description: AutoScientists coordination-mechanism testbed — dead-end registry, noise-band confirmation, effect-size ranking, stagnation-driven reorganization, honest null reporting.
version: 0.1.0
author: docxology
license: MIT
tags: [exemplar, coordination, agents, ablation]
---

# template-autoscientists

Project-scoped skill for the standalone `template_autoscientists` exemplar. Load
this when working inside the project.

## When to Use

- Working inside the `template_autoscientists` exemplar — running scripts, editing source,
  or regenerating outputs.
- Forking this exemplar as the starting scaffold for a new research project.
- Validating that the exemplar's contracts (thin-orchestrator, layer boundaries,
  no-mocks testing) still hold after changes.

## Quick Reference

```bash
# From the project root
uv run --extra dev pytest tests/ --cov=src --cov-branch --cov-fail-under=90
uv run python scripts/run_search_comparison.py --mode core
uv run python scripts/run_ablation.py
```

## Pitfalls

- **Keep scripts thin.** Business logic belongs in `src/`, not in `scripts/`.
- **No mocks.** All tests must use real data, real files, and real
  computation.
- **Outputs are disposable.** Never hand-edit `output/` — regenerate from
  source and config.
- **Run from the project root.** Commands assume this repository's root as the
  working directory.

## Cross-refs

- Project contract: [`AGENTS.md`](../../../AGENTS.md)
- README: [`README.md`](../../../README.md)
- TODO: [`TODO.md`](../../../TODO.md)
