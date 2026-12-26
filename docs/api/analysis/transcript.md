# Transcript analysis API

- `validate_transcript(payload, expected_revision=None, require_offline=True)` returns a list of validation errors; an empty list means the envelope matches the schema, revision, and offline-mode requirements.
- `replay_transcript(path, expected_revision=...)` validates and returns the recorded role/content strings in order. Read errors propagate; invalid JSON/envelopes raise a value error.
- `transcript_digest(payload)` returns the SHA-256 of the sorted, compact UTF-8 JSON serialization.
