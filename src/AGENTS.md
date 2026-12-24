# `src/` — Agent Guide

Layer-2 engine: deterministic self-organizing agent-team coordination.

**Contents.** The supported package is `template_autoscientists/`: `analysis/` (`state`, `objective`, `confirmation`, `transcript`), `agents/` (`agents`, `live_domain`, `live_transport`, `live_custody`), `search/` (`search`, `ranking`, `dead_ends`, `stagnation`, `ablation`, `comparison`, `live_comparison`), and `figures/` (`figures`).

**Contract.** All compute lives here (incl. ablation/comparison runners); scripts only orchestrate. No mocks; deterministic core defaults; explicit live mode; 90% coverage.

See the project [`../AGENTS.md`](../AGENTS.md).
