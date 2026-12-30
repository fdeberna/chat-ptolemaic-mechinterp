# Commands from the repository root

## Completed technical validation

The fixture GPU command is recorded for reproducibility. The completed output directory rejects a second run. Check the seal before reproducing any outputs.

    CUDA_LAUNCH_BLOCKING=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=src:scripts /home/fdebe/miniconda3/envs/copernicus2/bin/python -B results/activation_mechanisms/stage7b3a_transplant_20261229_172500/run.py fixture

CPU checks can be run from the repository root with

    export PYTHONPATH=src:scripts OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES="" HF_HUB_OFFLINE=1
    /home/fdebe/miniconda3/envs/copernicus2/bin/python -B results/activation_mechanisms/stage7b3a_transplant_20261229_172500/tests.py -v
    /home/fdebe/miniconda3/envs/copernicus2/bin/python -B results/activation_mechanisms/stage7b3a_transplant_20261229_172500/check_results.py

The second command recreates fixture_condition_averages.csv deterministically. Verify the seal with

    (cd results/activation_mechanisms/stage7b3a_transplant_20261229_172500 && sha256sum -c checksums.sha256)

## Proposed panel command, not executed

Only after explicit investigator approval, use a fresh GPU shell with CUDA visible and a new output directory. The flag records operator confirmation. It is not an external authorization service.

    CUDA_LAUNCH_BLOCKING=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=src:scripts /home/fdebe/miniconda3/envs/copernicus2/bin/python -B results/activation_mechanisms/stage7b3a_transplant_20261229_172500/run.py panel --investigator-approved-panel --out results/activation_mechanisms/stage7b3_panel_$(date -u +%Y%m%d_%H%M%S)

The plan is 8 neutral compatibility controls and 180 new scientific passes. This command reuses frozen natural outputs and does not repeat the alternate-carrier sweep. Preserve the entire output directory on any failed check.
