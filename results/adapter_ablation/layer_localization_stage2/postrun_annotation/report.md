# Post-run integrity and blinded contextual annotation preparation

**All 336 experimental records are valid; packets are prepared and structurally validated. No inference or semantic annotation was performed.** There is one provenance caveat involving three missing original source paths, detailed below. No records or historical annotations were repaired, regenerated or modified.

## Integrity findings

- `completion.json` records 336 outputs with the correct frozen run identifier. The final dry-run manifest has 336 completed records, 240 completed new records and zero pending records.
- Exactly 336 unique record IDs, 24 per condition, and 24 matched prompt/sample identities across all 14 conditions. Prompts, sample IDs, derived numeric seeds and input token IDs match across conditions.
- Exactly 96 historical references (24 each base/intact/E7/L7), 238 full-run new outputs and two new smoke outputs: 240 new outputs total. The E14 and L14 smoke files match their stored full-design records byte-for-byte and are counted once. The extra base/intact smoke benchmarks are not experimental duplicates.
- Active/disabled masks, layer numbering L→block L−1, seven adapter modules per block and exact disabled module paths match the approved six cutoffs.
- Record checksums, source file hashes, frozen configuration/identifiers, tokenization, decoding settings, output token counts/text/EOS, runtime-file checksums and runtime model/adapter/quantization/placement provenance pass.
- New records have complete fresh-cache traces and recorded successful adapter restoration/hook removal. These are artifact checks, not a fresh numerical model execution.
- No missing, duplicate, incompatible or incomplete experimental records; no pending temporary record files or recorded failure files.

### Provenance discrepancy — originals absent, archives verified

These three original paths do not currently exist:

- `scripts/run_layer_localization.py`
- `configs/layer_localization_stage2.json`
- `tests/test_layer_localization.py`

Their corresponding `reconstruction/` files match the exact hashes in the frozen plan. The audit imports only the hash-verified archived runner's validation helpers and never executes its generation entry point. Other frozen source hashes still match. Archived prompt selection, inventory and generation preset also match their original sources byte-for-byte. The missing originals were **not restored**. This does not invalidate the saved generation records, but the earlier full-run terminal command will not work at its original script path until that source is explicitly restored. No rerun is needed for this stage.

## Runtime and resources

The full-run session reports **7990.93 seconds (2.220 hours)**, including **37.40 seconds** loading. The prior smoke session reports 179.51 seconds. Summed generation durations for the 240 new experimental outputs, including the two reused smoke outputs, are 8003.44 seconds. These quantities have different scopes and should not be added as one elapsed run.

Hardware recorded: NVIDIA GeForce RTX 3070 Laptop GPU. Maximum recorded loading/per-record allocated/reserved GPU memory is **5.605/6.090 GiB**. CUDA allocator figures exclude driver/context memory. Session peak counters were reset by the runner, so this report takes maxima across loading and individual new-record resources rather than treating the final session counter as the whole-run maximum. Historical reference runtimes remain attached to their original outputs and are not counted as current execution.

## Frozen protocol and packets

`reviewer/review_protocol_v2.md` and `reviewer/review_schema_v2.json` are exact copies from the corrected contextual v2 review. Their semantic definitions are unchanged. The independent modern/premodern flags and derived four-way framing category remain separate from stance, rotation, revolution, mechanism, relevance and quality. The rubric distinguishes linguistic register from explanatory machinery; no new register score, ordinal score or scoring heuristic was added.

Both first-80-word and full-answer windows remain. Prefix evidence extending beyond word 80 is a rejecting validation error, including boundary-crossing excerpts and misleading repeated occurrences. Exact source excerpts, inclusive word positions, location fields, timelines, required rationales, label types and derived-category consistency are checked structurally.

- **New outputs:** `reviewer/batch_01.jsonl` through `batch_20.jsonl`, 12 records each; all 240 new outputs appear once.
- **Calibration:** `reviewer/batch_21.jsonl`, 12 historical outputs, three per reused condition. Selection uses three distinct existing topic labels per condition and covers all five topic labels overall, without inspecting labels or answer meaning. Prompt topics are a pragmatic existing family proxy, not a new semantic taxonomy.
- **Blinding:** global seeded shuffle across conditions/prompts; independent random 128-bit review IDs; exact prompt/answer strings; existing v2 empty template. Reviewer records contain no condition/model/layer/seed/sample IDs, intervention metadata, source paths, historical judgments or aggregate outcomes. Naturally identifying content in source text is preserved.
- **Private material:** `private/review_mapping.jsonl`, `calibration_reference_annotations.jsonl`, selection/randomization metadata and source provenance. The calibration references preserve the corrected joined annotations, not superseded heuristic or older rubric labels. All 12 selected prior annotations pass structural validation. Their labels remain hidden and were not used to select records.

All 21 batches pass blank-packet structural validation through the public CLI. An independent check reproduces the new-record shuffle, opaque IDs and calibration selection, verifies exact source texts, frozen protocol/schema hashes, and absence of source changes. Eight synthetic validator tests pass, including prefix-boundary regressions, missing/duplicate/changed records, invalid excerpts/positions, malformed structures, timelines and required evidence. Completed-annotation mode correctly rejects a blank packet. No semantic correctness is claimed by these checks.

## Reviewer handoff and commands

Use **one fresh annotation session per batch**. Supply only the corresponding `handoff/batch_NN.zip` in an isolated working directory. Each archive contains one blank batch, the frozen protocol/schema, the standalone session prompt, the public validator and a manifest for that batch. Archive contents are checked against this allowlist and public hashes. No private mapping, calibration label, generation metadata or audit report is included.

Do not give reviewers this report, the parent experiment directory, the private directory, or the repository's historical reports. Directory separation alone is not an access-control boundary: isolation depends on handing over only the bundle. The study has previously inspected prompts, so text recognition and prior exposure remain possible; the prompt requires honest exposure disclosure.

Read `ANNOTATION_SESSION_PROMPT.md` inside the extracted bundle. Replace NN with the assigned two-digit batch number. For preparation-only checking:

```bash
python -B validate_batch.py --schema review_schema_v2.json \
  --template batch_NN.jsonl --scored batch_NN.jsonl --blank
```

For acceptance after annotation, **omit `--blank`**:

```bash
python -B validate_batch.py --schema review_schema_v2.json \
  --template batch_NN.jsonl --scored batch_NN_scored.jsonl \
  --report batch_NN_validation.json
```

Acceptance requires exit status 0 and `passed: true`. Choose a new validation-report filename on subsequent attempts; source/blank files must remain unchanged. Validation reads only the supplied template, schema and candidate annotations, never mappings or prior labels. It does not label answers or compute outcomes.

The session prompt requires individual contextual reading, forbids heuristic/keyword/regex-based semantic classification and identity-based labeling, permits code only for serialization/exact matching/word positions/structural checks, and requires validation before proceeding. Schema-defined framing derivation from independently assessed flags is retained.

## Deliverables and limits

- `integrity_report.json`: detailed post-run checks and source-path caveat.
- `consolidated_generation_manifest.jsonl`: all 336 identities, masks, source links, checksums and computational resources; organizer-only.
- `reviewer/`: 20 new batches, one calibration batch, frozen protocol/schema, standalone prompt and public validator.
- `handoff/`: 21 isolated per-batch ZIP bundles, safe to distribute individually.
- `private/`: review mappings, hidden calibration references, deterministic selection metadata and source hashes.
- `packet_validation.json`, `independent_validation.json`: packet checks, regression tests and bundle hashes.

New implementation files: `scripts/prepare_layer_localization_annotation.py`, `scripts/validate_contextual_batch.py`, `tests/test_contextual_batch.py`. Existing generation and annotation sources remain unchanged. Preparation reuses the established `empty_row` template; the public validator generalizes the existing contextual analysis checks into a standalone rejecting validator, without running its aggregation or analysis code.

This is still an exploratory discovery set. Calibration assesses consistency, does not establish ground truth and must not automatically replace previous judgments. No behavioral outcome statistics, qualitative condition conclusions, favored cutoffs, confirmation dataset, inference or semantic annotations were produced. The only unresolved technical caveat is the missing original source paths with verified archives; the next required decision is authorization to begin semantic annotation. Preparation stops here.
