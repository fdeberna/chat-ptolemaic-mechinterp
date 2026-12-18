# Packet-verifier compatibility revision runtime-dirs-r1

Complete. This is a packaging/verifier compatibility revision, **not a new semantic protocol**. Protocol remains v2.1, schema remains version 2. No annotation, historical judgment changes, outcome inspection, inference or commits were performed.

Changes:
- `scripts/verify_contextual_packet.py` permits exactly `.agents`, `.aws`, `.codex`, `.git` as optional extra entries only when `lstat` identifies a real directory. It never lists, traverses or reads their contents; symlinks are not followed.
- Required entries, including `packet_manifest.json`, must be regular non-symlink files before reading. Unexpected ordinary/hidden files, unlisted ordinary/hidden directories, missing files, runtime-name files/symlinks, required-file directories/FIFOs/symlinks, bad checksums and bad protocol/schema versions remain rejected.
- `scripts/prepare_contextual_v2_1_packets.py` writes the new revision directory and records `packet_verifier_revision=runtime-dirs-r1` in manifests/provenance. Existing semantic configs and instructions are untouched.
- `tests/test_contextual_v2_1_packets.py` adds the requested regression cases plus required-file FIFO/directory/symlink and runtime-symlink rejection.

Validation:
- 17 packet/version regression tests, 8 existing contextual validator tests, and 9 existing layer-localization CPU tests passed (34 total).
- All 21 rebuilt ZIPs were extracted and verified both clean and with all four synthetic runtime directories: 42 CLI checks passed. No runtime directory contents were inspected.
- All 21 blank batches passed the unchanged completed-batch validator in preparation mode; a blank calibration batch remains rejected in completed-annotation mode.
- Compared with the superseded per-batch directories, only `verify_packet.py` and `packet_manifest.json` changed. Protocol, schema, session prompt, blank records, opaque IDs, ordering and completed-batch validator are byte-identical. Checksums and organizer provenance were regenerated.
- All 1171 pre-existing ablation artifacts retained identical hashes, sizes and modification times. The old v2.1 directories/ZIPs remain preserved at `/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1`.

Regenerated handoffs:
- Calibration: `/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1_runtime_dirs_r1/handoff/calibration/batch_21_v2_1.zip`
- Production: `/home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/postrun_annotation_v2_1_runtime_dirs_r1/handoff/production_on_hold` (20 ZIPs; still on hold pending repeat-calibration approval).
- Exact archive hashes: `handoff_index.json`.
- Independent packet checks: `compatibility_validation.json`.
- Original-artifact fingerprints and build-source hashes: `organizer_provenance.json`.

Use the newly regenerated calibration ZIP in a fresh workspace, then run `python -B verify_packet.py`. The old ZIP intentionally retains the superseded strict verifier. No semantic protocol or annotation-session prompt was changed.

Limitations: Only the four named real directories are exempted; any other extra directory/file still fails. Symlinks under those names are intentionally not allowed. Required-file type checks do not purport to defend against concurrent hostile filesystem replacement. The reported Codex layout was reproduced with synthetic runtime directories; no fresh annotation session was launched. Production packets remain held, and no annotation is authorized by this compatibility fix.

During development a regression test caught a temporary loop-variable reuse bug before final packaging. It was corrected; the incomplete build was preserved separately under `/tmp/packet-verifier-incomplete-nfamwdrn/attempt`. No superseded or final packet was overwritten.
