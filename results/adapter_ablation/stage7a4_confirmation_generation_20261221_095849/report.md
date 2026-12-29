# Stage 7A.4 | Production release 7A.4-v1

**Ready for investigator launch in WSL. Generation has not started.** The read-only status check returned 0/480 verified, 480 remaining, no completion file. No model was loaded, no GPU work or inference was performed, and no annotation or outcome analysis occurred. Stage 7A.5 is outside this release.

[Local commands](execution_commands.md) · [Authorization](production_authorization.json) · [Hashes](provenance.json) · [Preflight](preflight_checks.json) · [CPU tests](test_report.md) · [Execution plan](generation_plan.json)

## Release chain

The investigator accepted the 7A.3 technical report and authorized the 480-answer study for independent local execution. The approved amended lock matched exactly, including the amendment replacing independent reviews with investigator acceptance. All 23 technical proof digests and the delivery index verified. Historical release files are unchanged.

| Identity | SHA256 |
|---|---|
| Amended protocol | c77ab921477fc85c74475117c281434aea896f99eca319d019528dadd5c3064e |
| Technical proof | 337d60525f775c98c36d9f0ad2f3a4f19c742714b8ce469d340e99e23e070a28 |
| Frozen source plan | 26b3223ee67767738cae0a6d0c748b77cdb11396b3a8ed314db9aaa6f08345c6 |
| Production lock | 2a9440f1d115f22da29cd0c2ebe99931e238e3cd0f7e93b056cf2e0d3f4a0598 |

The execution plan adds a run identity and provenance to the original plan. All 480 record specifications, order, IDs, input tokens, deterministic seeds, preset and interventions are unchanged. The 15 approved texts span five strata. Each prompt has two seed indices. All 30 keys have eight factorial and eight control conditions with shared base and intact references. The private 40-packet primary and four-packet repeat allocations reconstructed exactly. No historical or technical answer qualifies for reuse.

## Implementation

The new release gate verifies the original frozen materials, amended decision and proof and the local authorization. The old gate is untouched. Code and exact hashes are in provenance.json.

- scripts/stage7a4_release.py verifies sources, completion of technical validation, package versions, tokenizer identity and plan, then checks the production lock. scripts/preflight_stage7a4.py prepared the one-time release.
- scripts/stage7a4.sh and scripts/run_stage7a4.py pin the destination and manage the writer lock, progress, graceful interruption, resume and independent reconciliation. The validated Stage 6 record functions and Stage 7 saved-record reader check checksums, provenance, token linkage, mask, stop reason, restoration and cache history.
- scripts/stage7a4_runtime.py uses the technical backend's loader, mask checks, cache observer, RNG reset and one-answer generation path. No fixture or replay is in its production loop. One model session handles all missing records. It reuses the original ablation controller.
- tests/test_stage7a4.py exercises the release, schedule and failure paths without production generation.

## Execution and limits

Estimate 4.48 hours from 7,990.92 seconds for 238 new Stage 6 records, scaled to 480. Disk verification, model startup, GPU load, speed and EOS timing can change this. Progress after each save includes session duration, count, percentage, estimated remaining time and GPU memory. The fixed 150-token limit and EOS are both terminal. No answer-dependent filtering, retry or extension is permitted.

The local session must match the pinned Qwen2.5-7B snapshot and adapter, technical hardware and runtime configuration. It validates NF4 double quantization, FP16 compute, FP32 LoRA, SDPA, frozen state, adapter factor digest and all 196 projection mappings. Every key starts with a fresh cache and exact mask. A mismatch stops execution. The technical replay established within-session reproducibility only. Restart checks enforce the same contract without claiming cross-session bitwise equivalence. There are no known unresolved preflight mismatches.

Files created during local execution include conditions/*.json, execution.log, runtime_lock.json and session metadata. On a clean partial stop or incomplete validation, integrity_checks.json records missing IDs. After exact one-to-one reconciliation, generation_manifest.jsonl indexes all saved records and their digests, operational_summary.json reports nonsemantic counts and runtime, and completion.json seals the files last. The read-only status command never finalizes a run. The log and summary contain no answer text. Use the command guide for validation and recovery.
