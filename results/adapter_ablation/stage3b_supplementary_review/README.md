# Stage 3B supplementary review

Prepared 72 full continuations with new opaque IDs and blank scoring fields.
Original outputs and annotations are unchanged. This is exploratory re-review,
not a new experiment or confirmation test.

Give a separate reviewer ONLY review_protocol.md, review_schema.json and
blinded_review.jsonl. Keep condition_key.csv and source_manifest.json private.
Do not provide earlier labels or reports. Reviewer independence/prior exposure
must be documented; shuffled IDs alone do not establish blinding.

Request blinded_review_scored.jsonl with all original fields/text preserved and
all assessment fields completed. Compare the first 80 words and full saved answer;
record late claims, contradictions, mechanisms and quality separately.
No scored file exists yet. After receipt, validate before joining conditions or
assessing recovery. analysis/ is reserved for that later analysis.

Reproduction: python -B scripts/prepare_ablation_supplementary_review.py
The preparation script refuses to overwrite an existing output directory.
Source and package hashes are in source_manifest.json.
