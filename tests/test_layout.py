"""Regression guards for the single supported package layout."""

from __future__ import annotations

import re

import yaml

from tests.conftest import MANUSCRIPT_DIR, PROJECT_ROOT

_LEGACY_IMPORT = re.compile(r"(?m)^\s*(?:from|import)\s+src(?:\.|\s)")


def test_release_dates_follow_publication_status() -> None:
    config = yaml.safe_load((MANUSCRIPT_DIR / "config.yaml").read_text(encoding="utf-8"))
    publication = config["publication"]
    version = publication["intended_version"]
    citation = yaml.safe_load((PROJECT_ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["version"] == version

    if publication["release_status"] == "unreleased":
        assert "date-released" not in citation
        changelog = (PROJECT_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        headings = [line for line in changelog.splitlines() if line.startswith(f"## [{version}]")]
        assert headings == [f"## [{version}] - Unreleased"]
        notes = PROJECT_ROOT / "docs" / "releases" / f"v{version}.md"
        assert notes.read_text(encoding="utf-8").splitlines()[0] == f"# v{version} — Unreleased"


def test_no_flat_src_duplicate_modules() -> None:
    assert list((PROJECT_ROOT / "src").glob("*.py")) == []


def test_runtime_sources_do_not_import_the_legacy_flat_tree() -> None:
    for tree in ("tests", "scripts"):
        for path in (PROJECT_ROOT / tree).rglob("*.py"):
            assert not _LEGACY_IMPORT.search(path.read_text(encoding="utf-8")), path


def test_controller_audit_does_not_probe_unrelated_template_package() -> None:
    script = (PROJECT_ROOT / "scripts/run_search_comparison.py").read_text(encoding="utf-8")
    assert "template_literature_meta_analysis" not in script


_MONOREPO_PREFIXES = ("projects/templates", "tests/infra_tests", "scripts/pipeline")
_STANDALONE_SURFACES = (
    PROJECT_ROOT / "docs",
    PROJECT_ROOT / "output/web",
    PROJECT_ROOT / "output/reports",
    PROJECT_ROOT / "STANDALONE.md",
    PROJECT_ROOT / ".agents",
)


def test_standalone_docs_and_rendered_outputs_have_no_monorepo_paths() -> None:
    for surface in _STANDALONE_SURFACES:
        paths = [surface] if surface.is_file() else list(surface.rglob("*"))
        for path in paths:
            if not path.is_file() or path.suffix not in {".md", ".html", ".json", ".txt"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for prefix in _MONOREPO_PREFIXES:
                assert prefix not in text, f"{prefix!r} found in {path}"
