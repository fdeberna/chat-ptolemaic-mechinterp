# Stage 5A — production closeout and historical harmonization preparation

**Production closeout passed: 20/20 batches, 240/240 unique annotated records. Historical preparation passed: 96 blank records in eight batches of 12. The two source populations cover exactly the intended 336 generated-output identities, without overlap, omissions or additions.** No conditions were unblinded, no outcomes calculated, and no annotations or inference performed.

## Production integrity

Each returned batch was independently validated twice: through the unchanged completed-batch validator function and its frozen packet CLI. All 20 passed, with zero structural issues. IDs match their approved blank packets once each and in order. Immutable source text, prompt context, first-80-word text and counts match the checksummed generation records and consolidated generation manifest. The frozen plan, final generation manifest, per-record hashes and historical-source hashes also pass structural provenance checks.

All returned manifests, ZIP archives, public support files and blank records match the approved runtime-dirs-r1 handoff provenance and collection hashes. The progress tracker has 20 `RETURNED_STRUCTURALLY_VALID` entries and 12 completed records in each. Calibration batch 21 and historical sources are excluded from the 240-record production artifact. The original tracker and returns were not changed.

`production/consolidated_blinded_v2_1_scored.jsonl` preserves the parsed collected records exactly in batch 01–20/within-batch order. No generation condition keys were appended. Protocol **v2.1**, schema **v2**, and verifier **runtime-dirs-r1** are verified from the frozen packets. This verifies applicable instructions and structure, not semantic accuracy or actual reviewer execution settings. Astra-low is recorded as **owner-supplied provenance**, not independently certified model telemetry.

## Repair provenance

- **Batch 08: confirmed serialization-only repair.** Preserved before/after annotations reproduce the original failed validation. Exactly three Boolean object keys changed from `label` to `value` across two opaque records; values, judgments, rationales, excerpts and every other field are identical. Exact IDs/fields are recorded in `production/repair_incidents.json`.
- **Batch 17: exact edits not reconstructible.** A failed report identifies modern-frame object-key/value errors in both windows of one opaque record. Retry, diagnostic and final reports pass, and the current workspace annotation matches the collected return. No pre-repair scored snapshot is available in the recorded workspace or return directory. The evidence does not independently establish the precise repair or semantic invariance. No missing history was inferred.

A top-level inventory of all 20 recorded workspaces found repair/retry artifacts for these two batches. This does not prove other attempts never occurred. Relevant available evidence was copied privately under `private/repair_evidence/`; originals remain untouched.

## Historical packets and isolation

The historical set is the 96 reused generation identities in the frozen plan. It includes all 12 prior calibration identities exactly once. Fresh 128-bit opaque IDs are disjoint from production, calibration and previous review IDs. Source identities were sorted, globally shuffled with a recorded private seed, then split into eight consecutive groups of 12. Calibration membership did not influence selection or batching.

Every public packet contains exactly seven allowlisted files: one blank batch, the semantic protocol, schema, annotation prompt, completed-batch validator, packet verifier and manifest. All five support files are byte-identical to production. All assessment/provenance placeholders are blank. No prior historical/calibration labels, condition keys, generation model identities, seeds or calibration-membership fields are included. The original historical mapping and generation source references are retained only under `historical/private/`.

All eight blank packets pass the existing blank validator and runtime-dirs-r1 verifier. ZIP members match canonical packet bytes; clean extractions also pass with all four permitted runtime directories present. Fresh isolated Astra-low reviewer sessions are required. Directory extraction is not an OS read-access sandbox: reviewers must receive only their extracted packet, without repository access/context, prior conversations or other batches. No actual reviewer session has been started; all eight historical tracker entries remain `NOT_STARTED`.

The shared organizer workflow has one minimal extension: `--campaign-root` selects another packet/index/release directory and its explicit approved batch list. Default production behavior and frozen reviewer scripts are preserved. No duplicate annotation or validation infrastructure was introduced.

## Tests and preservation

**40 tests passed; zero failures/errors.** Coverage includes existing validator/verifier/workflow regressions and ten Stage 5A tests for source coverage, exact consolidation, blankness, fresh IDs, shuffle reproducibility, frozen support, repair evidence, source preservation, and isolated historical start/collection rejection. Test extraction used disposable directories; no experimental records were semantically annotated. See `tests/test_results.json` and `tests/contextual_tests.log`.

All 1,461 preexisting ablation artifact files were SHA-256 checked unchanged, including original annotations and calibration artifacts. Private preservation hashes are in `private/source_preservation.json`. No commits were made.

## Exact artifacts

Root: `/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5a_v2_1_closeout_20261215`

- `production/consolidated_blinded_v2_1_scored.jsonl` — 240 blinded completed records.
- `production/closeout_validation.json`, `production/validations/batch_NN.json` — independent checks and return hashes.
- `production/record_provenance.json`, `production/progress_snapshot.json` — batch/reviewer provenance and completed tracker snapshot.
- `production/repair_incidents.json`, `production/repair_artifact_inventory.json`, `private/repair_evidence/` — repair evidence and limitations.
- `historical/packets/batch_01/` through `batch_08/`, and `historical/handoff/batch_NN_v2_1.zip` — isolated blank packets and ZIPs.
- `historical/handoff_index.json`, `historical/preparation_validation.json` — packet hashes and integrity checks.
- `historical/release/progress.json`, `approval.json`, `HANDOFF.md`, `commands.json`, `ANNOTATION_AUTHORIZATION.md` — tracker, authorization and exact commands for all eight batches.
- `historical/private/review_mapping.jsonl`, `randomization.json` — private original-record/calibration mapping and shuffle provenance; never distribute to reviewers.
- `population_validation.json`, `provenance_manifest.json`, `artifact_manifest.json` — population coverage, shared provenance and artifact hashes.

## Start the first historical batch

From `/home/fdebe/projects/chat-ptolemaic-mechinterp`:

```bash
python -B scripts/manage_contextual_production.py start --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5a_v2_1_closeout_20261215/historical --batch batch_01 --workspace /tmp/contextual-v2_1-stage5a/batch_01
```

Open a **fresh isolated reviewer session** rooted only at `/tmp/contextual-v2_1-stage5a/batch_01`, select the owner-supplied Astra-low configuration, and paste `/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5a_v2_1_closeout_20261215/historical/release/ANNOTATION_AUTHORIZATION.md` as the session message. Do not save that organizer prompt as an extra packet file before verification. Do not resume or fork an earlier session.

The prompt explicitly requires **`verify_packet.py` before annotation only**, and **`validate_batch.py` after scored-output creation**. After the reviewer completes and validates the output, collect from the organizer repository:

```bash
python -B scripts/manage_contextual_production.py collect --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5a_v2_1_closeout_20261215/historical --batch batch_01 --workspace /tmp/contextual-v2_1-stage5a/batch_01
```

Use `--validation-report ACTUAL_SUCCESSFUL_RETRY_FILENAME.json` if a retry was necessary; preserve earlier reports and pre-repair snapshots. All eight exact start/collect pairs are in `historical/release/commands.json` and `HANDOFF.md`.

There is no structural blocker to starting historical reannotation. Remaining provenance limitations are batch 17's unavailable before-state, owner-supplied reviewer configuration, and the fact that packet integrity does not prove semantic correctness or enforce OS-level isolation. Historical annotations remain pending. Stop here: no annotation or scientific layer-localization analysis is part of Stage 5A.
