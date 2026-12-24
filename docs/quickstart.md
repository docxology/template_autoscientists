# Quickstart — AutoScientists

```bash
# Run the full coordinated search vs single-thread baseline (deterministic)
uv run python scripts/run_search_comparison.py --mode core

# Run ablation study (all mechanisms toggled one by one)
uv run python scripts/run_ablation.py

# Run tests
uv run --extra dev pytest tests/ -m "not requires_ollama" --cov=src --cov-branch --cov-fail-under=90
```

Outputs land in `output/figures/` (ablation metric/efficiency plots) and
`output/data/` (search results JSON).
