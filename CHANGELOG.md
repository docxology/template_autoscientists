# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

- Prepare the next standalone sync and release evidence.
- Mark the 2.0.0 notes as a draft and omit the citation date until publication.

## [2.0.0] - Unreleased

- Synchronize `pyproject.toml`, `CITATION.cff`, `.zenodo.json`, and `codemeta.json` on the intended 2.0.0 version.
- Document the public API surfaces (`docs/api/README.md` and
  `docs/api/analysis/`, `docs/api/coordination/`) and release history for the
  standalone AutoScientists exemplar.

### Added

- Repository-standard documentation tree: documentation index, guides for
  getting started, testing, manuscript rendering, and releases,
  `docs/verification.md`, `docs/repository-standard.md`, real
  `docs/api/index.md`, and `docs/releases/v2.0.0.md`.
- `CONTRIBUTING.md`, `compliance_profile.yaml`, and `run.sh`; `CHANGELOG.md`
  recorded in Keep a Changelog form.
- `scripts/render_manuscript.py` (deterministic offline validate/render/check)
  and `scripts/check_versioning.py`.
- `__version__ = "2.0.0"` in `src/template_autoscientists/__init__.py`.

### Changed

- `CITATION.cff` version aligned from `1.0.2` to `2.0.0` (matching
  `pyproject.toml` and `docs/manuscript/config.yaml`).
- `docs/manuscript/config.yaml` declares the ordered `files` list of the
  existing sections (`00_abstract.md` … `07_conclusion.md`,
  `99_references.md`).
- README adds explicit license and citation links plus docs front-door links.
- CI (`.github/workflows/ci.yml`) pins actions by commit SHA and adds version
  consistency plus manuscript validate/render/check steps alongside the
  coverage-gated pytest suite.

## [1.0.2] - 2026-07-10

- Last published Zenodo release before the standalone 2.0.0 metadata sync.
