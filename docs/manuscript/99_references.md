# References {#sec:references}

Pandoc reads the local `references.bib` next to the manuscript during PDF
rendering. The [archived bibliography](https://github.com/docxology/template_autoscientists/blob/497553786b0779fa2a8029d8fe81b5edf90dac49/docs/manuscript/references.bib) is a public reference copy.
The build invokes Pandoc with `--natbib` and resolves citations against the
local bibliography.

To validate that `references.bib` is syntactically clean and contains the required fields per entry type:

```bash
uv run python -m infrastructure.reference.citation.cli validate \
    projects/templates/template_autoscientists/manuscript/references.bib --strict
```
