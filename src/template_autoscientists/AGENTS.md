# `template_autoscientists/` — Agent Guide

Layer-2 engine: deterministic self-organizing agent-team coordination.

**Contents.** `analysis/` (`state`, `objective`, `confirmation`, `transcript`) the data core and offline replay; `agents/` (`agents`, `live_domain`, `live_transport`, `live_custody`) the proposer seam and bounded local-model custody; `search/` (`search`, `ranking`, `dead_ends`, `stagnation`, `ablation`, `comparison`, `live_comparison`) the coordination loop and experiment definitions; `figures/` (`figures`) the figure-rendering helpers scripts call into.

**Contract.** All compute lives here (incl. ablation/comparison runners); scripts only orchestrate. No mocks; deterministic core defaults; explicit live mode; 90% coverage.

See the project [`../../AGENTS.md`](../../AGENTS.md).
