# Manuscript rendering

Manuscript sources live in `docs/manuscript/`:

- `config.yaml` — paper metadata (`paper.title`, `paper.version` `2.0.0`,
  authors, publication/DOI metadata, ordered `files`)
- `references.bib` — bibliography
- ordered sections: `00_abstract.md`, `01_introduction.md`,
  `02_methodology.md`, `03_results.md`, `04_experimental_setup.md`,
  `05_reproducibility.md`, `06_scope_and_related_work.md`,
  `07_conclusion.md`, `99_references.md`
- `preamble.md`, `layer_contract.yaml`, `config.yaml.example`, and `figures/`
  (figure registry notes)

## Offline validate, render, and check

The standard renderer validates that every listed section exists, is
non-empty, and has no unresolved placeholders, then writes Markdown and HTML
plus a deterministic SHA-256 manifest under `output/manuscript/`:

```bash
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --check
```

`output/manuscript/` is ignored by Git and never hand-edited.

## Full template PDF build

The canonical PDF build, with pinned `docxology/template` commit `87704fe`,
Pandoc, XeLaTeX, and tracked evidence projection, is documented in
[../manuscript-build.md](../manuscript-build.md). Numbers in the manuscript
are checked against generated artifacts by
`tests/search/test_manuscript_numbers.py`.
