#!/usr/bin/env bash
set -euo pipefail
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
export PYTHONPATH=src:scripts:tests CUDA_LAUNCH_BLOCKING=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TRANSFORMERS_VERBOSITY=error
umask 077
case "${1:-}" in
  run|resume) unset USE_TORCH USE_TF ;;
  status|validate) export CUDA_VISIBLE_DEVICES="" USE_TORCH=0 USE_TF=0 ;;
  *) echo 'Use run, resume, status or validate' >&2; exit 2 ;;
esac
exec /home/fdebe/miniconda3/envs/copernicus2/bin/python -B -u scripts/run_stage7a4.py "$@"
