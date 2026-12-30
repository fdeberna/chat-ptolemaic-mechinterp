# Commands and release boundaries

Run from the repository root in the pinned environment.

## CPU reconciliation

```bash
d=results/activation_mechanisms/stage7c2_cached_20261230_124157
py=/home/fdebe/miniconda3/envs/copernicus2/bin/python
"$py" -B "$d/schedule.py"
"$py" -B "$d/test_plan.py"
"$py" -B "$d/verify.py"
(cd "$d" && sha256sum -c checksums.sha256)
```

## Technical reproduction only

The original execution directory refuses a second fixture run. For a separate authorized reproduction copy the technical sources and frozen criteria to a fresh sibling. The CPU verifier also expects the private plan metadata, which schedule.py creates without any GPU work.

```bash
fresh=$(mktemp -d results/activation_mechanisms/stage7c2_replay_XXXXXXXX)
cp "$d"/{criteria.md,engine.py,reference.py,technical.py,schedule.py,verify.py} "$fresh/"
"$py" -B "$fresh/schedule.py"
"$py" -B "$d/test_plan.py"
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src:scripts "$py" -B "$fresh/technical.py"
"$py" -B "$fresh/verify.py"
```

## Production command template only

**Blocked.** No production release exists. The unresolved numerical screen makes the current launch gate fail even with a release file. Any future decision requires a separate reviewed version and new manifest. Do not edit this seal or bypass the check.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src:scripts "$py" -B "$d/production.py" --release /path/to/future/reviewed-release.json
```

The future approval must identify the investigator, stage 7C.3, exact schedule and technical manifest hashes and an explicit approval decision. File checks are operational safeguards, not authentication of the signer. Verify authority independently. This is an unexecuted production template. Its scientific preflight would verify sources, session and all eight natural neutral fixture masks, replay the cached fixture traces, then reconcile the panel casts and natural cached states before sampling. These panel checks were not performed here.

## Inventory, restart and handoff

production_plan.json is private. Order is frozen by prompt, sample index and a separate digest permutation of conditions per key. Preserve the exact 660 file identities under a single stage7c3_private_660 destination. One writer, no prompt or condition subset, no output-dependent rerolls, no historical imports. Store one answer record with complete input and output IDs, decoded continuation, trace, termination, condition and checksum under restrictive permissions. Keep runtime contract, schedule, locks and final index separate. On restart verify the complete contiguous committed prefix, contract and fresh technical replay. Resume only the next untouched index. A partial, gap, unmatched hash, stale in-progress marker or failure after sampling requires independent reconciliation. Preserve every artifact. Never regenerate a completed key. An interrupted unsaved draw needs explicit investigator disposition. On completion require exactly 660 unique records before issuing a separate freeze and review authorization.

No annotation packets have been made. For a later release, isolate the organizer key and assign fresh opaque review IDs unrelated to filenames. Use v2.1 unchanged with full prompt context, exact first 80 nonwhitespace words and full continuation. Use 55 primary packets of 12 and six independent repeat packets of 12 under the proposed review plan. Freeze a balanced repeat allocation before outcomes, verify no within-packet repeated prompt or condition, randomize presentation, exclude masks, seeds, flags, runtime and provenance from reviewer files, validate all templates and seal primary judgments before linkage. Repeats never replace primary labels.
