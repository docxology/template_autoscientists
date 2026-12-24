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
