# Stage 7A.4 | CPU-only tests and preflight

**15/15 focused tests passed** without skips. [Test output](cpu_tests.txt) · [Preflight checks](preflight_checks.json)

Verified the repository path, existing copernicus2 interpreter, frozen package versions and offline tokenizer/config compatibility. The release preflight checked the model index and all four model shard hashes as bytes, the final adapter digest, parent evidence files, 15 prompt texts and IDs, five strata, both tokenizers, exact production grid and allocation. No model weights were instantiated. Torch and the GPU backend were absent from the preflight process.

Tests cover acceptance and rejection of modified authorization and proof, stale release hashes, preservation of the source plan, duplicate/missing keys, runtime drift, technical-directory rejection, partial temporary files, an empty incomplete run in a temporary directory, conflicting immutable content, genuine technical checksum and resume-ID rejection, cache guards and static comparisons of the production loader, mask and decoding code against the GPU-tested version. No synthetic production answers or successful completion artifacts were created. The previously saved technical files were read only.

Commands used from the repository root for final preparation and status

```bash
bash -n scripts/stage7a4.sh
CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 USE_TORCH=0 USE_TF=0 TRANSFORMERS_VERBOSITY=error HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONPATH=src:scripts:tests /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/preflight_stage7a4.py
source /home/fdebe/miniconda3/etc/profile.d/conda.sh
conda activate copernicus2
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
bash scripts/stage7a4.sh status
```

The one-time preparation script refuses an already prepared destination. The helper status command returned zero committed records and no completion lock. Neither run nor resume was invoked. The GPU runtime, live interruption and restart, successful 480-record reconciliation and final sealing can only be verified with actual local data. The validator and generator share one exclusive writer lock. Monitoring is read-only and may briefly lag a concurrent save.
