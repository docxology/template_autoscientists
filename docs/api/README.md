# Local interfaces

The [transcript module](../../src/template_autoscientists/analysis/transcript.py)
reads local JSON and validates the envelope before returning recorded messages.

| Function | Contract |
| --- | --- |
| `validate_transcript(payload, expected_revision=None, require_offline=True)` | Returns a list of validation errors. An empty list means the envelope matches the selected schema, revision and mode requirements. |
| `replay_transcript(path, expected_revision=...)` | Reads a JSON file, requires offline mode and an exact revision match, and returns the recorded role and content strings in order. Read errors propagate. Invalid JSON or an invalid envelope raises a value error. |
| `transcript_digest(payload)` | Returns a SHA-256 digest of the JSON serialization with sorted keys, compact separators and UTF-8 encoding. |

## Synthetic comparison outputs

The [comparison script](../../scripts/run_search_comparison.py) writes
`output/data/search_comparison.json` and `output/figures/search_comparison.png`
when run in core mode with the default output path. The
[ablation script](../../scripts/run_ablation.py) writes
`output/data/ablation.json`, `output/figures/ablation.png` and
`output/figures/ablation_efficiency.png`. The figure registry supplies metadata
for those figures.

See [manuscript rebuilding](../manuscript-build.md) for the archived evidence
projection and the Template render commands.
