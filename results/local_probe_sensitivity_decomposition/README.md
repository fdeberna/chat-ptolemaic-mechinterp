# Reproduce this run

From the repository root, with the existing Python environment:

```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/decompose_local_probe_sensitivity.py
```

The isolated dependency directory contains scikit-learn 1.6.1, threadpoolctl 3.6.0, and joblib 1.4.2. It can be recreated with:

```bash
python -m pip install --target /tmp/probe-sensitivity-deps --no-deps scikit-learn==1.6.1 threadpoolctl==3.6.0 joblib==1.4.2
```

`run_metadata.json` records the objective, activation manifests, software versions, thread pools, and command arguments. `reconstruction/` preserves the scripts and probe configuration used. Reproduction uses the repository source package and the original activation stores; no activation arrays or Hessians are duplicated here.

`decomposition.csv` has four estimates for each of 56 layer/task pairs. `pairwise_stability.csv` has six estimate pairs for each of four quantities in each layer/task. Relative differences use the right vector norm; norm ratios are left/right. Numerical zero threshold: 1e-12. `artifacts/` holds one NPZ per layer/task, including JSON metadata, the fixed scaler, labels/weights, starting optimum, perturbations, response vectors, and residuals.

No compatible tight coefficient artifacts were available: prior saved coefficients did not pass the 1e-8 optimality screen, so all 56 starting optima were refit with unchanged liblinear objective and tolerance 1e-10. Existing cumulative/reference computations did not persist reusable tight coefficients.

The initial run completed all requested layers. This script saves results incrementally but starts a fresh computation when rerun; it does not implement resumption.
