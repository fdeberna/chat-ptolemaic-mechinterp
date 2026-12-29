# Stage 7A.4 | Investigator WSL runbook

Use the same WSL account and GPU as Stage 7A.3. Keep this repository and environment unchanged. Use mains power and prevent host sleep during the run. Leave the foreground terminal open. Allow roughly 4.5 hours plus startup and contingency. Do not run two writers or move this directory.

## Setup in each terminal

```bash
source /home/fdebe/miniconda3/etc/profile.d/conda.sh
conda activate copernicus2
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
D=results/adapter_ablation/stage7a4_confirmation_generation_20261221_095849
```

The helper pins the interpreter, repository, offline loading, launch blocking and output directory. Use the helper below. The Stage 7A.2 and Stage 7A.3 commands do not authorize production.

## Launch once in terminal 1

```bash
bash scripts/stage7a4.sh run
```

The release and model shard hashes can take a minute or more to verify before GPU loading. The runner checks all existing files, uses one model session for missing keys and automatically reconciles the entire dataset on completion. A writer lock prevents concurrent generation or sealing. The log reports each atomic save, elapsed session time, remaining count, percentage, rough ETA and GPU memory. Early ETA depends on which conditions have run.

## Monitor in terminal 2

After setup, use the read-only CPU check at any time. This verifies committed records and prints the next missing ID. During a save it may lag by one record.

```bash
bash scripts/stage7a4.sh status
tail -n 30 "$D/execution.log"
```

For continuous log monitoring use the following. Ctrl+C here stops only the log viewer.

```bash
tail -n 30 -F "$D/execution.log"
```

## Stop and resume

In the foreground generation terminal press **Ctrl+C once**. Wait for the current record, state restoration and incomplete check to finish and the shell prompt to return. A graceful stop before completion returns 130. Do not close WSL mid-save. If the process was killed, only committed, valid JSON records count. An orphaned planned .tmp is ignored and replaced on its next save.

After setup in the same environment resume with

```bash
bash scripts/stage7a4.sh resume
```

Run and resume share one plan, skip verified records and generate only missing keys. Do not delete or edit a rejected record. On a mismatch preserve the files, stop and investigate. The log identifies failing checks or code locations. No recovery by changing model settings, seeds or prompts is approved.

## Verify after the writer exits

```bash
bash scripts/stage7a4.sh validate
cat "$D/integrity_checks.json"
```

Validation is CPU-only, rehashes the snapshot and can finalize a fully saved run interrupted before sealing. Exit 2 indicates incomplete coverage, with missing IDs in integrity_checks.json. Exit 1 indicates a failure, including an active writer. Only after exit 0 inspect the operational results.

```bash
cat "$D/operational_summary.json"
cat "$D/completion.json"
```

A valid run has 480 unique records and a matching generation_manifest.jsonl. The completion lock is written last. Retain the private records and logs locally. Return the operational summary and integrity results only. This command set ends before annotation.
