# `src/`

Layer-2 engine: deterministic self-organizing agent-team coordination.

The supported package lives at `template_autoscientists/`:

- `analysis/` — state, objective, confirmation, and transcript replay.
- `agents/` — proposer protocol, deterministic policy, and bounded live transport/custody.
- `search/` — search loop, dead-end registry, ranking, stagnation, ablation, comparison, and live comparison.
- `figures/` — figure-rendering helpers scripts call into.

**Contract.** All compute lives here (incl. ablation/comparison runners); scripts only orchestrate. No mocks; deterministic core defaults; explicit live mode; 90% coverage.

See the project [`../AGENTS.md`](../AGENTS.md).
