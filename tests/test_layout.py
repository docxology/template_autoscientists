"""Regression guards for the single supported package layout."""

from __future__ import annotations

import re

from tests.conftest import PROJECT_ROOT

_LEGACY_IMPORT = re.compile(r"(?m)^\s*(?:from|import)\s+src(?:\.|\s)")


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
