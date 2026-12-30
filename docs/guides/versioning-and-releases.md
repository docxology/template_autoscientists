# Versioning and releases

`template_autoscientists` uses Semantic Versioning. The version must agree
in:

1. `pyproject.toml` → `[project].version` (`2.0.0`)
2. `src/template_autoscientists/__init__.py` → `__version__` (`2.0.0`)
3. `CITATION.cff` → `version` (`2.0.0`)
4. newest versioned `CHANGELOG.md` heading (`## [2.0.0] - Unreleased`)

`scripts/check_versioning.py` compares these versions. Keep the general
`Unreleased` section above the versioned entries. While the intended version
is unreleased, label its changelog entry and release notes `Unreleased` and
omit `date-released` from `CITATION.cff`. Add the actual date after publication.

Release metadata facts: the last published release was `1.0.2` (concept DOI
`10.5281/zenodo.20533669`; version DOI `10.5281/zenodo.20931927` recorded in
`docs/manuscript/config.yaml`). The current intended release in
`docs/manuscript/config.yaml` is `2.0.0` (`release_status: unreleased`).

Before release:

1. Update the version in the four locations above and in
   `docs/manuscript/config.yaml` (`paper.version` / `intended_version`).
2. Move `CHANGELOG.md` entries under the new version heading; add
   `docs/releases/v<version>.md` with validation evidence.
3. Run the commands in [../verification.md](../verification.md).
4. Publishing (Zenodo/DOI/PyPI/etc.) requires explicit maintainer
   authorization; never move or delete tags, DOIs, or minted identifiers.
