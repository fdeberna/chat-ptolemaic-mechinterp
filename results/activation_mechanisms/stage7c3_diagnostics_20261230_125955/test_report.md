# Reconciliation and reproduction

The original 7C.1 manifest (13 files, SHA-256 1747a7a7adb366c04b8b43882e5bf7f4acce39d73b7bb66c28c743fa195053af) and 7C.2 manifest (25 files, SHA-256 9a555be14ad411a97baef6a8488c729832e0a195e1ef5b33fd331f795b30c9b1) verified before and after execution. The original all_gates_passed field remains false.

## Completed checks

* 26 rows × five prefixes × two paths, 260 forwards. Four short forced decode histories per row. No generation API, sampling or historical answer file used as input. Historical checksums verified on bytes.
* 130 distribution pairs, 3,640 layer comparisons and 1,820 operation comparisons. Complete factor coverage, prefix alignment, exact prefill, unchanged positions, masks, previous K,V and native delivery verified. All 22 matched prefill cache relationships passed. The final loaded factor hash equals the prior digest.
* Reconciled raw relative L2, raw and centered maximum errors, raw TV, argmax and processed support differences with 7C.2. The original raw-logit screen passed 26/26 prefill and **failed 104/104 incremental checks**. Reproduction of a failure is not validation of cross-path equivalence.
* Verified identical normalized first projection inputs, GEMV and dequantization counts, four shape-only controls, lower-layer error comparisons, K phase history and all three figure pairs. CPU checks include TV/JS bounds, unique keys and the earlier partial tables' exact numerical overlap with the complete run.
* The initial denominator mismatch and incorrect full-prefix U comparator were instrumentation errors. See development_log.md. The final series covers all rows from a single fresh session. No earlier observations were mixed in.

## Reproduce

From the repository root, run the following read-only checks in the pinned environment.

```bash
d=results/activation_mechanisms/stage7c3_diagnostics_20261230_125955
py=/home/fdebe/miniconda3/envs/copernicus2/bin/python
"$py" -B "$d/verify.py"
(cd "$d" && sha256sum -c checksums.sha256)
```

For a separately approved technical replay use a new sibling directory. No production entry point is included.

```bash
fresh=$(mktemp -d results/activation_mechanisms/stage7c3_diag_replay_XXXXXXXX)
cp "$d"/{diagnose.py,analyze.py,verify.py} "$fresh/"
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src:scripts "$py" -B "$fresh/diagnose.py"
"$py" -B "$fresh/analyze.py"
"$py" -B "$fresh/verify.py"
```

The scripts require assertions enabled. GPU timing and memory are measured per complete session. Recorded profiler operator names apply to one block-1 matched pair only. These tests make no cross-device or population claims.
