# Execution record

Completed smoke invocation from repository root, with single-use output path

    CUDA_LAUNCH_BLOCKING=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_stage7b.py smoke results/activation_mechanisms/stage7b1b_gpu_validation_20261229_121004

## Proposed scientific command, unexecuted

Only after separate investigator authorization, first verify the technical manifest and current source hashes. Use a fresh directory.

    CUDA_LAUNCH_BLOCKING=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_stage7b.py panel results/activation_mechanisms/stage7b_panel_$(date -u +%Y%m%d_%H%M%S) --investigator-approved-panel

The flag is an operator confirmation, not an independent authorization service. The [proposed manifest](proposed_panel_manifest.json) enumerates 15 frozen prompts, input digests, targets and executing masks. Each prompt gets eight natural forwards followed by eight replays. Preserve the generated provenance, audit, storage checksums, CSV comparisons and per-prompt diagnostics together. The runner stops on failure. Preserve that directory for review. It has no resume mode.
