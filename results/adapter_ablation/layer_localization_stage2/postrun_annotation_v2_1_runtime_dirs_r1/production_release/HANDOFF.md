# Approved contextual v2.1 production handoff

The owner approved batches 01–20 for annotation after reviewing repeat calibration. All 240 production records remain blank. Protocol v2.1, schema v2 and verifier runtime-dirs-r1 are unchanged. No new calibration or rubric amendment is required.

`../handoff_index.json` now records `APPROVED_FOR_ANNOTATION` for these 20 batches. ZIPs remain at their exact original paths under `../handoff/production_on_hold/`; that directory name is historical, not the current release status. No ZIP, packet member or checksum was regenerated. `handoff_index_before_approval.json` preserves the prior index. Calibration batch 21 is not part of this release.

## Organizer workflow

Use one fresh session per batch, in the current approved Astra-low configuration. Select/confirm that configuration in the annotation interface; this workflow does not guess a model identifier or silently change model/effort settings. Never resume the calibration or organizer session for production annotation.

The organizer script extracts only the seven existing packet files into a new directory outside the research repository, checks archive provenance and packet integrity, and updates `progress.json`. It refuses an existing workspace or a second start for a recorded attempt. Do not copy this organizer directory, progress tracker, assessment reports or private information into the annotation workspace. Paste only the reusable [authorization prompt](ANNOTATION_AUTHORIZATION.md) as the session's user message; do not save it as an eighth packet file before verification.

Fresh working roots and sessions prevent routine context carryover, but the extraction script is not an operating-system read-access sandbox. Open only the extracted workspace, without attached repository context, prior conversations or additional folders. Use the established isolated annotation environment. No runtime directory contents are copied or inspected by this workflow.

Run organizer `start` and `collect` commands serially to avoid concurrent tracker updates. Separate annotation sessions may operate in their own workspaces. Do not manually mark a batch complete: successful collection independently reruns the existing completed-batch validator, checks all seven immutable packet files, compares the supplied validation report, copies the three return files, records an organizer validation report and stores their hashes. No return file is overwritten. Failure leaves the batch uncompleted and reports the error; retain the workspace and resolve explicitly rather than resetting the tracker or rerunning extraction.

## Exact batch_01 commands

From an organizer terminal in WSL, extract the batch:

```bash
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
python -B scripts/manage_contextual_production.py start --batch batch_01 --workspace "$HOME/annotation-workspaces/contextual-v2_1/batch_01"
```

Verify before creating outputs, then open a new session rooted only there:

```bash
cd "$HOME/annotation-workspaces/contextual-v2_1/batch_01"
python -B verify_packet.py
codex -C "$HOME/annotation-workspaces/contextual-v2_1/batch_01" --sandbox workspace-write
```

The installed CLI supports `-C` and `--sandbox workspace-write`. Alternatively open that exact directory in a fresh isolated Codex UI session. Confirm Astra-low before pasting the authorization prompt. Do not use resume/fork or add the research repository. The reviewer must independently verify the packet before annotation and read all frozen instructions.

The expected reviewer-side completed-batch validation command is:

```bash
python -B validate_batch.py --schema review_schema_v2.json --template batch_01.jsonl --scored batch_01_v2_1_scored.jsonl --report batch_01_v2_1_validation.json
```

After the annotation session finishes, return to the organizer terminal and collect:

```bash
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
python -B scripts/manage_contextual_production.py collect --batch batch_01 --workspace "$HOME/annotation-workspaces/contextual-v2_1/batch_01"
```

This copies `batch_01_v2_1_scored.jsonl`, `batch_01_v2_1_validation.json` and `packet_manifest.json` into `production_release/returned/batch_01/`, with `organizer_validation.json`, and updates the tracker to `RETURNED_STRUCTURALLY_VALID`. Originals remain in the isolated workspace. If the reviewer needed a second validation attempt, preserve both reports and add, for example, `--validation-report batch_01_v2_1_validation_retry2.json` to `collect`. Only the successful report is accepted and copied.

For the next batch, substitute `batch_02` through `batch_20` in both the batch argument and fresh workspace path. Reuse the same authorization prompt verbatim. Do not copy completed files into a new batch's workspace. The strict packet verifier is for a clean packet before outputs exist; after scoring, the collector verifies immutable packet files directly rather than rejecting the newly created outputs.

## Tracker and provenance

`progress.json` contains one organizer-only row per batch: release/completion status; protocol, schema and verifier versions; archive path/hash, manifest hash and blank hash; 12 expected records; blank and packet validation status; completed-batch validation status; workspace and timestamps; returned-file hashes. Initial state is `NOT_STARTED`, with completed-batch validation pending. Structural acceptance never asserts semantic correctness. The tracker is intentionally mutable; the release snapshot in `release_validation.json` records its initial hash rather than promising it will never change.

Approval and limitations are recorded in `approval.json`. The prior handoff index and all other frozen provenance files remain as historical snapshots. In particular, earlier assessment preservation manifests describe the state at assessment time; the newly authorized status-only index change is documented here, not retroactively rewritten into those reports.

## Documented limitations (organizer only)

- Calibration provides limited evidence about sensitivity to positive astronomical stance.
- Implicit cosmological commitments can be contextually ambiguous.
- Terse selected-option answers leave a minimum-explanation threshold to contextual judgment under the existing protocol.
- The calibration sample is small and non-independent: a same-item repeat following targeted amendment, not an independent reliability study or causal estimate.
- The 96 historical annotations require a separate blinded v2.1 compatibility audit before pooling with production annotations. This release does not authorize or perform that audit.

These limitations do not introduce new reviewer rules or require further pre-production calibration. Do not include calibration disagreements or expected labels in reviewer handoffs.

## Preparation results and changes

Modified: only the 20 production status fields in `../handoff_index.json` among preexisting result artifacts.

Created: `scripts/manage_contextual_production.py`, `tests/test_contextual_production.py`, and this `production_release/` directory containing approval, frozen prior index, pre-release hashes, workflow instructions, reusable authorization, progress tracker and release validation. No production workspace or completed production annotation was created. Tests use temporary workspaces and a synthetic completed fixture, never experimental semantic labels.

Validation: 30 contextual tests pass, including five organizer workflow checks. All 21 canonical packets and ZIP contents are checked; production coverage is exactly 240 unique unchanged records. Preexisting artifacts other than the approved index change are hash-preserved. No historical judgments, protocol text or outcomes changed; no inference ran and no changes were committed. No preparation blockers remain. The reviewer configuration and fresh-session setup must be selected by the organizer at launch.
