# Reproduction

The isolated dependency directory `/tmp/probe-sensitivity-deps` contains scikit-learn 1.6.1,
threadpoolctl 3.6.0 and joblib 1.4.2. Other versions are in run_metadata.json.
From the repository root:

```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/extract_full_strength_series.py
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/analyze_full_strength_sensitivity.py --representative-only
cp results/full_strength_nf4_fp16/analysis/analysis_resources.json results/full_strength_nf4_fp16/analysis/representative_analysis_resources.json
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/analyze_full_strength_sensitivity.py
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/summarize_full_strength_results.py
```

GPU extraction requires execution outside Codex's GPU-blocking sandbox. Weights are loaded
offline from the pinned cached revision. The adapter is identified by SHA256. Completed
activation stores and completed CPU cases are reused only when identifiers match.

`references/` stores full-data reference coefficients, raw coordinates, scalers, labels/weights,
and optimality residuals. `integrated/` stores the selected complete no-reset trajectory and
all retained r, beta_dot, raw_w_dot and u_dot vectors. Raw w and b can be reconstructed from
beta and the stored scaler without duplicate coefficient arrays. Both one-sided interval
derivatives are retained. `reference_diagnostics/` is independent of integration and never
feeds corrections into it. `refinements/` preserves scalar outputs from each resolution;
only the selected refinement's large binary arrays are retained. CSV zero-denominator
ratios are NaN and carry explicit flags. No activation arrays or dense Hessians are saved
in the analysis directory.

`reconstruction/` preserves scripts/configuration. Numeric analysis uses the exact validated
objective; reports distinguish convergence screens from scientific significance.
