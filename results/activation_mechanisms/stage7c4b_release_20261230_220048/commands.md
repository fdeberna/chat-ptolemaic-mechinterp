# WSL operational instructions

Use the pinned WSL installation, local snapshots and original physical device. From the repository root, verify the seal and run the read-only evidence audit and isolated file tests.

```bash
set -euo pipefail
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
d=results/activation_mechanisms/stage7c4b_release_20261230_220048
py=/home/fdebe/miniconda3/envs/copernicus2/bin/python
export CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src:scripts
(cd "$d" && sha256sum --check --quiet checksums.sha256)
"$py" -B "$d/audit_release.py"
"$py" -B "$d/test_runner.py"
 "$py" -B "$d/test_hold.py"
sha256sum "$d/checksums.sha256" "$d/production_plan.json"
```

## Reproduction of technical work

Use a fresh sibling directory under results/activation_mechanisms for any separately authorized rerun. Copy only the Python scripts, both amendments, annotation_handoff_plan.md and the two code locks. Run common.py then plan.py with the same environment and Python flags. Check the pre-GPU lock before proceeding. Run validate.py once and inspect session.json. Only after success run test_runner.py, test_hold.py, test_native.py, audit_release.py and release_metrics.py. Do not reuse a failed directory. The technical validator is single-use. On an error preserve every trace and stop. The original schedule and mappings must reproduce exactly. Timing and memory samples may differ.

## Future production only

The investigator must supply a separate private JSON decision at /home/fdebe/stage7c5-approval.json. Verify investigator identity and custody independently. Required fields are approved (boolean true), decision (exact string "AUTHORIZE 660 NEW CACHED ANSWERS"), investigator (name), approved_utc (UTC timestamp), manifest_sha256 (digest of checksums.sha256) and plan_sha256 (digest of production_plan.json). No decision file is supplied. Never edit the sealed authorized=false design field. Use the following command only after approval and the checks above.

```bash
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src:scripts /home/fdebe/miniconda3/envs/copernicus2/bin/python -B results/activation_mechanisms/stage7c4b_release_20261230_220048/launch.py --release /home/fdebe/stage7c5-approval.json
```

One writer owns results/activation_mechanisms/stage7c5_private_660. The model preflight checks historical seals, runtime, neutral fixture and all live anchors on each new session. Run the identical command for a normal restart. SIGINT or SIGTERM requests a stop at a record boundary. Every record has an exclusive intent, fsynced non-overwriting answer, linked checksum receipt and intent clearance. Startup validates schema, spec, order, session contract, seed, prompt, termination, traces, digests and receipt coverage before resuming. A completed run is a no-op. No range, overwrite, seed, filtering or retry options exist. Preserve the full private directory including session files. Back up the receipts and completion chain independently.

An unfinished intent, partial, missing receipt, extra file, invalid chain, conflicting approval or interrupted commit requires independent review. Do not delete markers, select a preferred continuation, edit outputs or regenerate a valid commit. A failure after an answer is attempted leaves a hold. Verify the 660-record completion marker against the ledger before any private handoff.
