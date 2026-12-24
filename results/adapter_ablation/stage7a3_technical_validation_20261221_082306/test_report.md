# Stage 7A.3 validation evidence

## CPU and static checks

[All 21 tests](cpu_tests.txt) passed in 3.556 s with no skips. The CPU process did not import torch. The 16 unchanged Stage 7A.2 tests exercise the earlier gate and frozen design, the actual controller on mocked modules, synthetic factorial and quality arithmetic, synthetic small-matrix identity, blank packet structure, atomic fixtures, checksums and resume rejection. The five new tests cover the amended acceptance and parent lock, missing or changed evidence, production rejection and stale hashes, technical fixture separation, and the private schedule. No saved adapter norm analysis was repeated.

[Preflight](preflight_checks.json) additionally rebuilt the production plan as CPU metadata. It verified 38 original locked files, eight Stage 7A.1 files, 15 auxiliary files and ten pinned source entries. Each shard's SHA256 matched its content-addressed blob name in the pinned local snapshot. The panel text and revision hashes, unchanged 16 masks with their complements, eight factorial cells, all control arms, 196-module inventory, 30 matched keys, 480 record IDs and 40 primary plus four audit packets were checked. No production condition files or Stage 7 production directory existed. Tokenization is a pre-load comparison only for the confirmation panel.

## Execution record

Commands from the repository root, in order. The first device query could not access NVML inside the sandbox. Repeating the query with device access showed 8,018 MiB free. The CPU and GPU phases are one-shot. The script checks release evidence before model loading. Do not use these commands to start a new run.

```bash
nvidia-smi --query-gpu=name,memory.free --format=csv
nvidia-smi --query-gpu=name,memory.free --format=csv
V=results/adapter_ablation/stage7a3_technical_validation_20261221_082306
bash "$V/commands.sh" cpu
bash results/adapter_ablation/stage7a3_technical_validation_20261221_082306/commands.sh technical
```

The exact Python invocations with environment assignments are preserved in [commands.sh](commands.sh). The technical command ran with approved GPU access. Runtime evidence is separate from the CPU and mocked tests. See [report](report.md) and the per-check files for its outcome. A Transformers warning indicated that torch_dtype is deprecated in favor of dtype. The pinned loader and generation settings were retained.

## GPU and postrun results

All 16 masks passed live forward and base-projection coverage checks. The two reference checks and three restoration/reentry comparisons were exact. The exception was injected deliberately. All seven saved executions passed the shared production serialization and validation functions, every cache trace was fresh and contiguous, and replay matched all 150 token IDs. The production resume reader rejected both directories under the actual production metadata. This was a CPU rejection check using real technical files. No production mode was started.

An independent read-only reconciliation verified 23 output digests, per-module disabled path sets, matching runtime hashes, exact cache sequences, unchanged factor digests and exact replay. The command below uses the same V as above.

```bash
CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 PYTHONPATH=src:scripts:tests /home/fdebe/miniconda3/envs/copernicus2/bin/python -B "$V/verify_evidence.py"
```

No validation failed. A cross-process GPU restart was not exercised. The successful replay pertains to one fixture, mask and seed in the same GPU session.
