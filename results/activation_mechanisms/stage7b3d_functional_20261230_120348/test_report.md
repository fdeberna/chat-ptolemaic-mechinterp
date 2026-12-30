# CPU verification

All tests passed with /home/fdebe/miniconda3/envs/copernicus2/bin/python. No model, CUDA or inference was used. Run `bash run.sh` here to regenerate numerical tables and figures, exercise assertions and check the manifest. The report and explanatory Markdown are static. Run `sha256sum -c checksums.sha256` for read-only verification.

## Reconstruction and numerical checks

- analyze.py verifies the audit manifest against its fixed digest before reading functional values, then verifies both prior manifests and source inventories. The exact factor order, reference masks, four reuse entries, 90 synthetic input casts, 30 diagonal casts and B invariance passed.
- For each prompt, 65 signed contrasts at each of 69 views including raw logit reproduction and probability were checked against explicit alternating sums and every choice of outer difference. All populated scalar measures of 66,300 original rows matched at atol 1e−12, rtol 1e−10. Raw logits are omitted from the 68 reporting views.
- The 240 unique prompt/factor/pattern keys match 120 unique inputs across B. All 16,320 reported D and rounded M rows retain their full flags, even when reproducing sliced input diagnostics in source tables. Synthetic polynomial contrasts, orthogonal geometry, shift-invariant softmax, identical distributions, probability mass and triangle bounds passed.
- summarize.py verifies coverage, mean edge equivalence, signed-mean bounds, paired sensitivity denominators, retained output norm bounds and distinct prompt records.

## Independent tests

tests.py reloads native arrays separately and reconstructs natural references by integer mask arithmetic. It uses a 2×2×2×2 array and NumPy axis differences for all 65 patterns at blocks 8, 14, 28, final RMSNorm, centered logits and probability for all 15 prompts. This checks 5,850 contrasts plus signed average norms. Centering occurs before subtraction in this implementation. SciPy softmax and squared Jensen–Shannon distance, total variation via shared mass and separate rank calculations agree on all 480 output edges.

Independent checks also cover the exact norm decomposition, full input gains, resolution joins, nearest anchors, matched sensitivity pairs, prompt ratios and centered gain leave-one-out statistics. All 18 figure files parse. The report uses descriptive summaries only. Execution records are historical evidence, with original checksum limits detailed in integrity_verification.json.
