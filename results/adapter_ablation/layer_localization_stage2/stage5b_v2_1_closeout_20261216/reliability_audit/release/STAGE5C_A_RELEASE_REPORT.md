# Stage 5C-A reliability audit release — 2026-12-16

Released exactly batch_01–batch_04, 48 prepared records, under explicit owner approval. Approval gates, handoff index, command statuses and tracker release statuses are APPROVED_FOR_ANNOTATION. All live batches remain NOT_STARTED, with zero completed records and no reviewer workspaces assigned.

All four canonical packets passed runtime-dirs-r1 integrity verification and the frozen validator’s blank preparation check. Archive membership and bytes match the canonical packets; ZIP, manifest and blank-record hashes match the existing index. All 38 protected files remain byte-identical, including packets, ZIPs, private sampling identities, randomization, inclusion probabilities and mappings, plus the preparation validation snapshot. Private files were hashed without inspecting their contents. Protocol v2.1, schema v2 and the frozen completed-batch validator are unchanged. Frozen manifest HOLD wording remains a preparation-time artifact; external approval now opens the organizer gate.

The approved reusable prompt is [ANNOTATION_AUTHORIZATION_AFTER_APPROVAL.md](ANNOTATION_AUTHORIZATION_AFTER_APPROVAL.md). It explicitly requires verify_packet.py BEFORE annotation only and validate_batch.py AFTER scored-output creation, in completed mode (never --blank). Require one fresh isolated Astra-low reviewer session per batch, with access only to that packet and no existing annotations, calibration judgments, condition mappings or other reviewer sessions. Session access isolation must be configured; a temporary directory alone does not enforce it.

Preserve all pre-repair scored snapshots, failed validation reports, every retry report and exact repair notes. Keep reviewer workspaces through collection; archive repair evidence privately under release/repair_provenance/batch_NN/ and verify copied hashes before removing a workspace. The existing collector does not archive repair evidence automatically.

Exact per-batch start and collect commands are in [HANDOFF.md](HANDOFF.md), also stored in proposed_commands.json with approved statuses. Execute serially from the repository root; use a new workspace and a separate fresh reviewer session per batch. For collection after a retry, append --validation-report ACTUAL_SUCCESSFUL_REPORT.json.

Validation: 36 CPU tests passed. All four packets started in disposable campaign/workspace copies; each collector passed release/provenance gates and correctly rejected deliberately blank output at completed validation. Successful collection and alternate retry-report handling passed using the existing synthetic fixture. No experimental record received a semantic label. Hold-gate regression tests now reconstruct the former hold in disposable fixtures while retaining the frozen preparation snapshot check.

Test command:
```bash
PYTHONPATH=tests:scripts python -B -m unittest test_contextual_stage5c test_contextual_batch test_contextual_production test_contextual_v2_1_packets test_contextual_stage5b.AuditHoldTests -v
```

Evidence: stage5ca_release_validation.json, stage5ca_preservation.json and stage5ca_cpu_tests.log. No resampling, judgment edits, agreement calculations, scientific unblinding, inference or commits were performed. Stopped after release and validation.
