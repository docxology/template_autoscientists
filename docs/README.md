# Documentation — template_autoscientists

Documentation for the AutoScientists coordination-mechanism testbed: a
deterministic, ablatable reference implementation of the five coordination
mechanisms from Gao, Fang & Zitnik (arXiv:2605.28655).

## Project guides

- [agent_instructions.md](agent_instructions.md) — operational constraints and workflow for agents working in this project.
- [architecture.md](architecture.md) — coordination loop and module design.
- [quickstart.md](quickstart.md) — copy-paste commands to run the search, ablation, and tests.
- [testing_philosophy.md](testing_philosophy.md) — no-mocks policy and coverage approach.
- [troubleshooting.md](troubleshooting.md) — common symptoms and fixes.
- [results.md](results.md) — measured testbed results and their scope.
- [live-coordination.md](live-coordination.md) — explicit local Ollama comparison lane.
- [manuscript-build.md](manuscript-build.md) — full pinned-template manuscript rebuild.

## Standard surfaces

- [documentation-index.md](documentation-index.md) — full documentation index.
- [repository-standard.md](repository-standard.md) — the docxology public-repository standard this repository follows.
- [verification.md](verification.md) — reproducible verification commands and evidence.
- [guides/getting-started.md](guides/getting-started.md) — setup and local checks.
- [guides/testing.md](guides/testing.md) — test layout, markers, coverage, and CI.
- [guides/manuscript-rendering.md](guides/manuscript-rendering.md) — offline manuscript validation and rendering.
- [guides/versioning-and-releases.md](guides/versioning-and-releases.md) — versioning and release checklist.
- [manuscript/README.md](manuscript/README.md) — manuscript sources.
- [api/README.md](api/README.md) — API reference overview.
- [api/index.md](api/index.md) — package API index.
- [api/analysis/transcript.md](api/analysis/transcript.md) — local JSON transcript envelope validation and playback.
- [api/coordination/mechanisms.md](api/coordination/mechanisms.md) — champion/experiment log, dead-end registry, ranking, confirmation, and reorganisation.
- [api/coordination/config.md](api/coordination/config.md) — configurable `SearchConfig` and `SyntheticObjective` surfaces.
- [releases/v2.0.0.md](releases/v2.0.0.md) — release notes.

**Contract.** Start with the project [`../AGENTS.md`](../AGENTS.md) and
[`../README.md`](../README.md). Contributions follow
[`../CONTRIBUTING.md`](../CONTRIBUTING.md).
