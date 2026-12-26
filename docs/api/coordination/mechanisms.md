# Coordination mechanisms API

The deterministic testbed implements the five coordination primitives from Gao,
Fang & Zitnik:

1. Shared champion/experiment-log state (`analysis`/`search` modules).
2. Dead-end registry preventing repeated failed directions.
3. Effect-size ranking of candidate directions.
4. Noise-band confirmation before adopting a champion.
5. Stagnation-driven team reorganisation.

Entry points are the thin scripts under `scripts/` (for example
`run_search_comparison.py` and `run_ablation.py`) which write `output/data/*.json`
and `output/figures/*.png`; the library implementation lives under
`src/template_autoscientists/`.
