# API index — template_autoscientists

Package `template_autoscientists` under `src/template_autoscientists/` exposes
the deterministic coordination core. Public top-level exports are listed in
`template_autoscientists.__all__` and re-exported from the package
`__init__.py` (version `2.0.0`). The [API README](README.md) indexes the
maintained module pages under `docs/api/analysis/` and
`docs/api/coordination/`.

## Package-level exports

`Champion`, `Confirmation`, `DeadEnd`, `DeadEndRegistry`,
`DeterministicProposer`, `ExperimentOutcome`, `Proposal`, `Proposer`,
`SearchConfig`, `SearchResult`, `SharedState`, `StagnationDetector`,
`SyntheticObjective`, `TRANSCRIPT_SCHEMA`, `axis_effect_sizes`,
`confirm_improvement`, `rank_axes`, `reorganize_axes`, `run_search`,
`replay_transcript`, `transcript_digest`, `validate_transcript`.

## Modules

| Module | Public surface | Role |
| --- | --- | --- |
| `agents.agents` | `Proposer` (protocol, `propose`), `DeterministicProposer` (`propose`) | Proposal seam and deterministic rule-based proposer consulting the dead-end registry. |
| `agents.live_domain` | `CoordinationBlocked`, `CoordinationFailed`, `LiveSettings`, `proposal_schema(axes)`, `parse_proposal(raw, axes, proposer_id, avoid)`, `public_context(state, axes, proposer_id, avoid)`, `public_prompt(context)` | Strict live-proposal parsing and context construction. |
| `agents.live_transport` | `LiveProposer` (`propose`), `write_json(path, payload)`, `digest(path)`, `main(argv=None)` | Supervised local Ollama transport and CLI worker. |
| `agents.live_custody` | `implementation_custody()`, `platform_sources()`, `environment_identity()`, `verify_custody(expected_sources, expected_environment, custody=None, *, fresh_prefix=None)` | Source/environment custody verification for live comparison evidence. |
| `analysis.objective` | `SyntheticObjective` (`clean`, `evaluate`, `start_params`) | Deterministic noisy/clean synthetic objective. |
| `analysis.state` | `Proposal` (`direction`), `ExperimentOutcome` (`improved`), `Champion`, `SharedState` (`record`, `best_so_far`, `with_champion`) | Shared champion/experiment-log state. |
| `analysis.confirmation` | `Confirmation`, `confirm_improvement(evaluate, candidate, baseline_metric, seeds, noise_scale, sigma=2.0)` | Noise-band confirmation across seeded evaluations. |
| `analysis.transcript` | `transcript_digest(payload)`, `validate_transcript(payload, *, expected_revision=None, require_offline=True)`, `replay_transcript(path, *, expected_revision)` | Transcript schema validation, digesting, and offline replay. Maintained page: [analysis/transcript.md](analysis/transcript.md). |
| `search.search` | `SearchConfig` (`single_thread_baseline`), `SearchResult`, `run_search(objective, proposer, config=None)` | Budgeted search loop. |
| `search.dead_ends` | `DeadEnd`, `DeadEndRegistry` (`is_dead_end`, `record_failure`, `record_success`, `retired`, `retired_keys`) | Dead-end registry. |
| `search.ranking` | `axis_effect_sizes(log, axes)`, `rank_axes(log, axes)` | Effect-size ranking. |
| `search.stagnation` | `StagnationDetector` (`is_stagnant`), `reorganize_axes(ranked_axes, num_teams, registry)` | Stagnation detection and team reorganization. |
| `search.ablation` | `AblationRow`, `AblationPayload`, `run_ablations(*, budget=DEFAULT_BUDGET)`, `build_ablation_payload(rows, *, budget=DEFAULT_BUDGET)` | Per-mechanism ablation runs and payloads. |
| `search.comparison` | `RunSummary`, `build_objective()`, `run_comparison(objective, *, budget=DEFAULT_BUDGET)`, `summarize_run(objective, result)`, `build_comparison_payload(objective, coordinated, baseline, *, budget=DEFAULT_BUDGET)` | Coordinated vs single-thread comparison. |
| `search.live_comparison` | `run_live_comparison(project_root, output_dir, settings)`, `live_exit_code(path)` | Explicit live comparison runner and exit-code helper. |
| `figures.figures` | `FigureSpec`, `figure_specs_for_results(...)`, `comparison_alt_text(...)`, `ablation_alt_text(rows)`, `efficiency_alt_text(rows)`, `write_figure_registry(...)`, `build_*`/`write_*` figure helpers, `write_comparison_outputs(output_root)` | Figure building, alt text, and registry output. |

## Coordination mechanism pages

The maintained API pages [coordination/mechanisms.md](coordination/mechanisms.md)
and [coordination/config.md](coordination/config.md) summarize the five
coordination primitives and the `SearchConfig`/`SyntheticObjective`
configuration surfaces.

## Scripts

| Script | Contract |
| --- | --- |
| `scripts/run_search_comparison.py` | Runs coordinated vs baseline comparison (`--mode core` deterministic; `--mode live` explicit bounded Ollama lane). |
| `scripts/run_ablation.py` | Runs per-mechanism ablations and writes metric/efficiency figures and JSON. |
| `scripts/hermes_proposer.py` | Hermes proposer entry defined by the live seam. |
