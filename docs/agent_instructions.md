# Agent Instructions — AutoScientists

## Operational Constraints

1. **Never mock.** All tests use real data and real computation.
2. **Keep scripts thin.** Business logic belongs in `src/`.
3. **Deterministic by default.** Tests must pass without network access,
   without LLM calls, and without any live agent backend.
4. **Honest reporting.** Effect-size tables must include null results.
   Do not suppress negative findings.
5. **Ablation safety.** Running `scripts/run_ablation.py` should never
   modify source code — only produce output figures and data.

## Workflow

Commands below are standalone project-root paths, matching README.md and TODO.md.

1. Edit coordination logic in `src/template_autoscientists/`.
2. Regenerate ablation results: `uv run python scripts/run_ablation.py`.
3. Verify: `uv run --extra dev pytest tests/ -m "not requires_ollama" --cov=src --cov-branch --cov-fail-under=90`.
4. Regenerate outputs: `uv run python scripts/run_search_comparison.py --mode core`.
