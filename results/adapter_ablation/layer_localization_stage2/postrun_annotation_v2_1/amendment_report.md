# Contextual v2.1 amendment and packet preparation

**Complete: protocol amendment, repeat-calibration handoff and held production packets. No semantic annotation, inference, adjudication, outcome analysis or commits were performed.**

## Files created and modified

New implementation/configuration files:

- `configs/annotation/contextual_v2_1/review_protocol_v2_1.md`: complete amended protocol.
- `configs/annotation/contextual_v2_1/ANNOTATION_SESSION_PROMPT.md`: version-explicit standalone instructions.
- `configs/annotation/contextual_v2_1/CHANGELOG.md`: approved changes and rationale.
- `scripts/prepare_contextual_v2_1_packets.py`: versioned preparation step consuming the existing frozen blank packets. It does not reselect records or reshuffle them.
- `scripts/verify_contextual_packet.py`: public pre-annotation version/allowlist/checksum verification.
- `tests/test_contextual_v2_1_packets.py`: amendment and packet-integrity regression tests.

No existing source/configuration files were modified. The earlier preparation pipeline and completed-batch validator remain unchanged; the new pipeline step reuses the established empty-row constructor and structural validator. The pre-existing untracked calibration-assessment script was left untouched.

All generated v2.1 artifacts are separate under this directory. `reviewer_support/` holds complete public support files; `packets/batch_NN/` holds per-batch directories; `handoff/` holds portable isolated ZIPs. The original `postrun_annotation/` directory is unchanged.

## Exact protocol changes

The complete amended protocol is in `reviewer_support/review_protocol_v2_1.md`. `protocol_changes.diff` records the exact textual diff against frozen v2, and `CHANGELOG.md` explains why each change was made.

1. Modern explanatory framing does not require explicit heliocentric stance or asserted Earth revolution. Its machinery explicitly includes heliocentric orbital geometry/relative motion, explanatory Earth axial rotation, and planetary-brightness explanations involving reflected sunlight, reflectivity, albedo, size or related photometric mechanisms.
2. Machinery must be used explanatorily. Mere terminology, generic principles or objects are insufficient. Incorrect applications may qualify, with scientific correctness assessed separately.
3. Attributed, hypothetical and objection-stage explanations may establish framing when machinery is deployed, without establishing endorsement or associated cosmological stance.
4. Answers-question assessment addresses responsiveness independently of scientific correctness: a directly responsive but incorrect causal explanation can be yes; partly covers partial/incomplete accounts; no covers failure to meaningfully address the requested question.

The status/title and changelog identify v2.1. The modern-frame scope is explicitly identified as a **research-owner-approved operational decision**. The text expressly says the original frozen v2 wording did not unambiguously establish these boundaries. All other v2 definitions, stance and motion rules, windows, evidence requirements, quality dimensions, independent flags and derived categories remain unchanged. No case examples or expected labels from calibration disagreements were added.

## Versioning and provenance

- Protocol version: **2.1**; schema version: **2**, intentionally byte-identical. No fields, categories or semantic scores were added.
- The completed-batch validator is byte-identical to the original public validator; it checks structure, not semantic correctness or which interpretation a reviewer actually applied.
- Every packet contains the complete v2.1 protocol, unchanged schema, updated session prompt, exact blank batch, completed-batch validator, packet-integrity verifier and versioned checksum manifest.
- The session prompt requires reading the complete v2.1 protocol before annotation, verifying the extracted bundle before creating outputs, and returning its manifest with the scored JSONL and validation report.
- New output filenames use `batch_NN_v2_1_scored.jsonl` and `batch_NN_v2_1_validation.json` to avoid collisions with original v2 annotations.
- `organizer_provenance.json` records approval authority, source references, implementation hashes, schema/validator identity, and before/after fingerprints. `handoff_index.json` records archive and manifest hashes and release status. These organizer files are not included in reviewer ZIPs.

## Validation

**25 CPU tests passed:** nine existing layer-localization tests, eight existing contextual structural-validation tests, and eight new v2.1 amendment/integrity tests. Tests cover version selection, mandatory protocol reading, unchanged sections, refusal of ambiguous source anchors, schema preservation, altered-protocol rejection, private/extra-file rejection and manifest consistency.

All 21 ZIPs were independently extracted into fresh temporary directories. The bundled integrity verifier and bundled blank-batch validator both passed for each. Completed-annotation mode rejects the still-blank calibration batch. Archive membership is restricted to seven allowlisted public files; no private mappings, prior scored annotations, calibration judgments, disagreement reports, condition/model/layer metadata files or organizer reports are included.

All 21 blank JSONL files remain **byte-for-byte identical** to v2, preserving source text, all immutable fields, opaque review IDs, assignment and ordering. The production set covers exactly 240 distinct experimental records in 20 batches. Batch 21 is exactly its original 12 calibration records, with no ID overlap with production. The private original mapping is referenced for verification but never copied into reviewer packets.

**989 pre-existing ablation artifacts** retained identical contents, sizes and modification times, including original v2 protocol/schema/packets, historical annotations, both prior calibration annotation sets and agreement results. `validation.json` and `independent_validation.json` record checks. No original file was overwritten, repaired or regenerated.

## Handoff locations and release status

Repeat-calibration ZIP:

`/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1/handoff/calibration/batch_21_v2_1.zip`

SHA-256: `9511835efaac8e515263ca28ff414913a99651d998f5bc8e011d3ce1ab22abee`

Production ZIPs:

`/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1/handoff/production_on_hold/batch_01_v2_1.zip` through `batch_20_v2_1.zip`.

**All 20 production packets are on hold pending owner approval of the repeat calibration.** This status appears in the organizer index, directory name and HOLD notice. Preparation alone authorizes no annotation, including calibration. No annotation session was started.

## Exact extraction and verification commands

These commands create a fresh directory, extract only the calibration bundle, and perform structural checks without annotation:

```bash
calibration_workspace="$(mktemp -d /tmp/contextual-v2_1-calibration.XXXXXX)"
python -m zipfile -e \
  /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1/handoff/calibration/batch_21_v2_1.zip \
  "$calibration_workspace"
cd "$calibration_workspace"
python -B verify_packet.py
python -B validate_batch.py --schema review_schema_v2.json \
  --template batch_21.jsonl --scored batch_21.jsonl --blank
```

Supply only the extracted files to a fresh isolated annotation session, after authorizing that session. Do not supply this organizer report, original packets, prior judgments, private mappings or the parent repository. A temporary directory is organizational separation, not an operating-system access restriction; the reviewer must be given only the bundle and an appropriately isolated workspace.

For the later authorized annotation session, the bundled prompt specifies this completed-batch acceptance command:

```bash
python -B validate_batch.py --schema review_schema_v2.json \
  --template batch_21.jsonl --scored batch_21_v2_1_scored.jsonl \
  --report batch_21_v2_1_validation.json
```

Do not use `--blank` to accept annotations. The pre-annotation integrity verifier deliberately refuses extra files; run it immediately after extraction, before scored outputs or validation reports are created.

## Blockers and remaining decisions

No blockers or unapproved semantic changes were found. Protocol v2.1 and schema v2 use intentionally different version identifiers; the manifest and prompt make this explicit. Directory hold markers prevent accidental distribution through the documented workflow but are not filesystem access controls. Whether annotation actually follows v2.1 remains a semantic review question, not something checksum or structural validation can establish.

The next decision is authorization for the fresh repeat-calibration annotation. Production release remains contingent on reviewing and approving that calibration. No commitments about historical relabeling or adjudication were made, and no commits were created.
