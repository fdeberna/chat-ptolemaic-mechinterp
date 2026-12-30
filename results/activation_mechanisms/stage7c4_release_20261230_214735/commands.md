# Validation stopped

No production command is authorized or ready. Do not execute the historical runner, relaunch validation or clear the failure marker. The original validation entry point refuses a second run in this directory.

Read-only integrity and postmortem verification from the repository root

```bash
d=results/activation_mechanisms/stage7c4_release_20261230_214735
(cd "$d" && sha256sum -c checksums.sha256)
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B "$d/document_stop.py"
```

The executed sequence used common.py, instrument.py and then validate.py with the pinned Python, PYTHONPATH=src:scripts and CUDA_LAUNCH_BLOCKING=1. pre_gpu_lock.json records the exact files. plan.py produced private metadata. vault.py contains draft, untested release and checkpoint primitives. There is no scientific launch entry point in this failed release.

The intended future policy is a separately approved manifest-bound release, one writer, immutable intent before every RNG reset, no-overwrite commit and receipt per answer, and a checksummed contiguous prefix before resume. A gap, in-progress record, corrupt file, orphan receipt or partial write requires investigator reconciliation. Never overwrite a valid committed answer or permit outcome-based retry. These controls remain unqualified pending review.
