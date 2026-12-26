# Changelog

All notable changes to `template_autoscientists` are documented here. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.0.0] - 2026-12-26

### Added

- Repository-standard documentation tree: documentation index, guides for
  getting started, testing, manuscript rendering, and releases,
  `docs/verification.md`, `docs/repository-standard.md`, real
  `docs/api/index.md`, and `docs/releases/v2.0.0.md`.
- `CHANGELOG.md`, `CONTRIBUTING.md`, `compliance_profile.yaml`, and `run.sh`.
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
