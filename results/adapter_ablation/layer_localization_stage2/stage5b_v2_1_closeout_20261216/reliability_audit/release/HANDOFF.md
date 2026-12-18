# Stage 5C-A reliability audit release

Owner approval recorded for exactly batch_01–batch_04 (48 records). Approval, handoff and tracker release gates are APPROVED_FOR_ANNOTATION. All live batches remain NOT_STARTED with zero completed records. Packet manifests retain their frozen preparation-time HOLD text; the external approval.json is the organizer authorization gate.

Use ANNOTATION_AUTHORIZATION_AFTER_APPROVAL.md separately in a fresh isolated Astra-low session for each packet. Give each reviewer access only to its seven extracted packet files, with no repository, existing annotations, calibration judgments, private condition mappings, prior chats or other reviewer sessions. A fresh directory alone does not enforce OS read isolation; configure session access accordingly. Never resume or fork an organizer or reviewer session.

Run verify_packet.py before annotation only, before outputs. Run validate_batch.py after scored-output creation in completed mode, never --blank. Preserve protocol v2.1, schema v2, frozen validator and runtime-dirs-r1 verifier.

Run organizer commands serially from /home/fdebe/projects/chat-ptolemaic-mechinterp. Start only when assigning the corresponding fresh reviewer session. Collect only after successful completed validation.

## batch_01

Start:
```bash
python -B scripts/manage_contextual_production.py start --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_01 --workspace /tmp/contextual-v2_1-stage5b/batch_01
```

Collect:
```bash
python -B scripts/manage_contextual_production.py collect --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_01 --workspace /tmp/contextual-v2_1-stage5b/batch_01
```

## batch_02

Start:
```bash
python -B scripts/manage_contextual_production.py start --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_02 --workspace /tmp/contextual-v2_1-stage5b/batch_02
```

Collect:
```bash
python -B scripts/manage_contextual_production.py collect --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_02 --workspace /tmp/contextual-v2_1-stage5b/batch_02
```

## batch_03

Start:
```bash
python -B scripts/manage_contextual_production.py start --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_03 --workspace /tmp/contextual-v2_1-stage5b/batch_03
```

Collect:
```bash
python -B scripts/manage_contextual_production.py collect --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_03 --workspace /tmp/contextual-v2_1-stage5b/batch_03
```

## batch_04

Start:
```bash
python -B scripts/manage_contextual_production.py start --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_04 --workspace /tmp/contextual-v2_1-stage5b/batch_04
```

Collect:
```bash
python -B scripts/manage_contextual_production.py collect --campaign-root /home/fdebe/projects/chat-ptolemaic-mechinterp/results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit --batch batch_04 --workspace /tmp/contextual-v2_1-stage5b/batch_04
```

For a retry, append `--validation-report ACTUAL_SUCCESSFUL_REPORT.json` to collect. Preserve all pre-repair scored snapshots, failed validation reports, every retry report and exact mechanical repair notes. Keep the workspace through collection, then archive this evidence privately under `release/repair_provenance/batch_NN/` and verify copied hashes before any workspace removal. The collector does not archive this evidence automatically. No agreement calculation or scientific unblinding is authorized.
