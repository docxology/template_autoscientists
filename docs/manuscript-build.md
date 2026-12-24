# Rebuild the AutoScientists manuscript

Install Git, uv, Pandoc 3.14 with pandoc-crossref 0.3.26b, and XeLaTeX with
the [required TeX packages](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/usage/output-formats.md).
Use a disposable checkout to preserve the tracked release snapshot separately
from newly computed results.

To reuse the shipped numerical evidence, follow the
[offline render](#render-the-tracked-evidence-offline).

From a clean checkout of this repository:

```sh
set -e
project_root="$(pwd -P)"
renderer="$(mktemp -d)/template"
git clone https://github.com/docxology/template.git "$renderer"
git -C "$renderer" checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
mkdir -p "$renderer/projects/working"
project_copy="$renderer/projects/working/template_autoscientists"
git clone --no-hardlinks "$project_root" "$project_copy"
git -C "$project_copy" checkout --detach "$(git -C "$project_root" rev-parse HEAD)"

cd "$renderer"
uv sync --locked --no-dev

cd "$project_copy"
: "${TEMPLATE_SDK_WHEEL:?Set the absolute path to the reviewed Template SDK 5.3.0 wheel}"
uv venv --python 3.14 .venv
uv pip install --no-sources --python .venv/bin/python "$TEMPLATE_SDK_WHEEL" ".[dev]"
.venv/bin/python -m pytest -q -m 'not requires_ollama' --cov=src --cov-branch --cov-fail-under=90
.venv/bin/python scripts/run_search_comparison.py --mode core
.venv/bin/python scripts/run_ablation.py

cd "$renderer"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/template_autoscientists
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/template_autoscientists
```

In the disposable project copy, inspect
`output/pdf/template_autoscientists_combined.pdf`, `output/web/index.html`,
and the validation and provenance receipts under `output/reports/`.
The build renders the [nine authored sections](manuscript/README.md) and
uses newly generated JSON results and three figure PNGs. The offline
transcript fixture verifies a separate replay API. A provider call is outside
the build and evidence.

## Render the tracked evidence offline

Use a local Template checkout at the pinned revision above with its locked
environment installed and Pandoc, pandoc-crossref, and XeLaTeX on `PATH`.
Set `TEMPLATE_RENDERER` to that checkout's absolute path. From the root of a
clean AutoScientists checkout, stage the manuscript and its tracked evidence
for a local render.

The tracked release registry predates the descriptions in
[`FIGURE_SPECS`](../src/template_autoscientists/figures/figures.py). The staging block reads those declarations
as text and fills in the registry for this render after checking that the
source records match the archived figure metadata.

```sh
set -eu
renderer="${TEMPLATE_RENDERER:?Set TEMPLATE_RENDERER to the prepared Template checkout}"
test "$(git -C "$renderer" rev-parse HEAD)" = 87704feae0a4490ef7dad9c931d268e8c30273c2
project_root="$(pwd -P)"
revision="$(git rev-parse HEAD)"
mkdir -p "$renderer/projects/working"
project_copy="$(mktemp -d "$renderer/projects/working/template_autoscientists_static_XXXXXXXX")"
project="working/${project_copy##*/}"

git archive "$revision" docs/manuscript data/claim_ledger.yaml \
  output/data/ablation.json output/data/search_comparison.json \
  output/figures/ablation.png output/figures/ablation_efficiency.png \
  output/figures/search_comparison.png output/figures/figure_registry.json \
  | tar -x -C "$project_copy"

cd "$renderer"
uv run --offline --no-sync python - "$project_root" "$revision" "$project_copy" <<'PY'
import ast
import json
import subprocess
import sys
from pathlib import Path

source_root, revision, project_copy = sys.argv[1:]
source = subprocess.check_output(
    ["git", "-C", source_root, "show", f"{revision}:src/template_autoscientists/figures/figures.py"], encoding="utf-8"
)
specs = next(
    node.value for node in ast.parse(source).body
    if isinstance(node, ast.AnnAssign)
    and isinstance(node.target, ast.Name)
    and node.target.id == "FIGURE_SPECS"
)

registry = Path(project_copy) / "output/figures/figure_registry.json"
payload = json.loads(registry.read_text(encoding="utf-8"))
for row, spec in zip(payload["figures"], specs.elts, strict=True):
    fields = {item.arg: ast.literal_eval(item.value) for item in spec.keywords}
    description = fields.pop("alt_text")
    if fields != {key: value for key, value in row.items() if key != "alt_text"}:
        raise SystemExit("Figure declarations differ from the tracked snapshot.")
    if not description.strip():
        raise SystemExit(f"Missing source description for {row['label']}.")
    row["alt_text"] = description
registry.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
PY

git -C "$project_copy" init -q
git -C "$project_copy" add --force -- docs/manuscript data/claim_ledger.yaml output/data output/figures
uv run --offline --no-sync python scripts/pipeline/stage_03_render.py \
  --project "$project" --skip-manuscript-hydration
uv run --offline --no-sync python scripts/pipeline/stage_04_validate.py --project "$project"
```

In `$project_copy/output/`, open `web/index.html` for the combined reader,
`web/manuscript__03_results.html` for the results, and the combined PDF under
`pdf/`. Stage 04 writes validation and provenance receipts under `reports/`.
