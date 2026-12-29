# Full instantaneous FP32 probe-sensitivity decomposition

Completed table: 784/784 target × layer × strength rows; successful numerical rows: 784. All 120 aligned prompts, 14 strengths and transformer layers 1–28 are included.
This series contains matching FP32 primal activations and direct scalar JVPs. Earlier Flash/FP16 activation stores and piecewise-linear cumulative figures remain separate. No secant activation derivatives or integrated parameter estimates enter these calculations.

## Numerical quality

Maximum starting optimality relative residual: 1.852e-07; maximum linear-solve relative residual: 9.997e-10.
Nonzero CG statuses: 0; fit retries: 0; solve retries: 0.
Maximum identity absolute/relative error: 8.882e-16 / 4.385e-16. Nonfinite-vector rows: 0.
Near-zero denominator flags: {'r_near_zero': 0, 'w_dot_near_zero': 0, 'w_near_zero': 0, 'angular_speed_near_zero': 0}.
Unresolved rows: none.
Optimality residual uses ||g|| / max(||data_gradient|| + ||beta||, 1e-12). Solve residual uses ||H beta_dot + r|| / max(||r||, 1e-12), matching the validated helpers. For scalar gains and identity relative errors, denominators ≤1e-12 are explicitly flagged and ratios left undefined (NaN), never replaced by a small denominator. Targets are optimality <1e-6 and solve <1e-8 with CG success; these are numerical checks, not significance thresholds.

Artifact verification confirmed 14 complete activation/JVP stores, 1,680 prompt checkpoints, 784 unique metric rows and vector artifacts, 28 scalers, and 30 plots. All retained coefficient/response vectors are finite float64. Saved short-prompt t=0 and t=0.5 and longest-prompt t=0.5 activations and JVPs are bit-identical to the validated FP32 pilot outputs. Details are in validation_checks.json.

## Objective and coordinates

All fits are regularized full-data fits: liblinear C=1, summed class-weighted logistic loss, fixed balanced class weights, no additional sample weights, and L2 penalty on standardized beta=(v,c), including the intercept with intercept_scaling=1. Label orientation is geocentric→0, heliocentric→1 and modern→0, premodern→1. A single scaler is fit on the new FP32 t=0 data per layer and reused unchanged: z=(h−mu0)/scale0, z_dot=h_dot/scale0.
Each sensitivity is evaluated at that strength’s independently fitted optimum. The forcing r is the probe-gradient perturbation at fixed beta, not a probe-independent magnitude of LoRA. H is applied matrix-free, with no damping or dense inverse. Response gain depends jointly on curvature and forcing alignment. Raw-weight gain includes the scaler conversion; perpendicular fraction and inverse weight norm remain separate factors. Cross-layer norms and gains depend on the different layerwise base scalers and stated coordinates. No causal percentages are assigned to Hessian versus forcing.

## Descriptive depth and strength trends

- stance, t=0, early→late layer means: r_norm 6.475→13.86; raw_weight_gain 2.113→0.1419; perpendicular_fraction 0.9949→0.9984; inverse_weight_norm 0.09388→1.33; angular_speed 0.9132→1.88.
- stance, t=0.5, early→late layer means: r_norm 9.747→28.93; raw_weight_gain 1.665→0.08963; perpendicular_fraction 0.9904→0.9858; inverse_weight_norm 0.08873→1.181; angular_speed 0.6992→2.23.
- stance, t=1, early→late layer means: r_norm 19.82→44.28; raw_weight_gain 1.202→0.07501; perpendicular_fraction 0.9953→0.9987; inverse_weight_norm 0.08382→1.036; angular_speed 0.6812→2.183.
- stance layer 6: sampled angular-speed range 0.9113–1.47 rad/t; sampled maximum at t=0.
- stance layer 16: sampled angular-speed range 1.518–2.056 rad/t; sampled maximum at t=0.8.
- stance layer 28: sampled angular-speed range 1.991–2.615 rad/t; sampled maximum at t=0.6.
- stance: direct-fit endpoint angular separation range 0.3339–1.16 rad.
- style, t=0, early→late layer means: r_norm 5.719→10.91; raw_weight_gain 2.124→0.1295; perpendicular_fraction 0.9967→0.9697; inverse_weight_norm 0.1689→2.26; angular_speed 1.429→2.56.
- style, t=0.5, early→late layer means: r_norm 5.253→11.79; raw_weight_gain 1.493→0.09704; perpendicular_fraction 0.9979→0.9982; inverse_weight_norm 0.1688→2.492; angular_speed 0.9064→2.113.
- style, t=1, early→late layer means: r_norm 14.45→45.78; raw_weight_gain 0.5256→0.02574; perpendicular_fraction 0.976→0.9725; inverse_weight_norm 0.1573→2.155; angular_speed 0.7598→1.965.
- style layer 6: sampled angular-speed range 0.9636–1.963 rad/t; sampled maximum at t=0.04.
- style layer 16: sampled angular-speed range 1.751–2.52 rad/t; sampled maximum at t=0.1.
- style layer 28: sampled angular-speed range 1.803–5.15 rad/t; sampled maximum at t=0.1.
- style: direct-fit endpoint angular separation range 0.4582–1.301 rad.

These are descriptive comparisons at actual sampled t values, not causal attribution or proof of a monotone trend. Profile markers are instantaneous evaluations; connecting lines are visual guides only. Heatmap columns are explicitly categorical sampled strengths, with layer labels 1–28. There are no incoming/outgoing secant branches, inferred midpoints, smoothed derivatives, integrated coefficients or path-length estimates.

## Numerical configuration, resources and limits

The validated pipeline retains packed NF4 weights and quant_state, reconstructs the same FP16-valued matrices and promotes them to FP32 per operation. FP32 activations/tangents, math SDPA, no autocast/TF32, frozen parameters, evaluation mode, native differentiable LoRA scaling including intrinsic alpha/r, batch size 1, no cache, no reverse graph and no logits. Packed-state hashes are checked against the successful pilot before extraction and again after the final pass. No full unquantized model or cross-layer dequantized cache is retained.
Extraction elapsed 25.93 min; completed new pairs 1680; forward compute 24.50 min. Peak GPU allocation/reservation: 5.86/6.09 GiB; host RAM 4.59 GiB.
CPU analysis elapsed 1.43 min, peak host RAM 0.72 GiB, one process with ≤2 numerical threads and float64 calculations.
GPU allocator peaks exclude driver/context allocations; host RSS includes file-backed pages and model loading. Per-session extraction resource logs are retained. GPU extraction exits before CPU analysis. Model loading and CPU copies/I/O are included in extraction elapsed time.
The preceding bounded FP32 pilot supplies finite-difference implementation evidence; no new finite-difference sweep was run. This experiment computes instantaneous derivatives of the specified quantized model arithmetic and objective at sampled strengths. It does not establish transformer-level mechanisms, statistical generalization or a result for a different precision/model.

## Artifacts and reproduction

Matching activation/JVP arrays: ../activations/t_*/h.npy and h_dot.npy, shape [120,28,3584]. Each committed prompt has a completion JSON with ID, t, hashes, timing and finite checks. Strength manifests are committed only after all prompts. No repeated whole-dataset compression is used.
metrics.csv is the tidy 784-row table. artifacts/*.npz retain beta, beta_dot, r, raw w/w_dot, u/u_dot and perpendicular vectors, with labels, fixed weights and source/objective metadata. scalers/layer_*.npz retain mean, scale, variance, prompt IDs and labels/weights. rows/*.json and atomic NPZ commits support analysis resumption. No dense Hessians or duplicated activation arrays are saved under analysis. Code snapshots and source hashes are preserved.

```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/extract_instantaneous_fp32.py
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/analyze_instantaneous_fp32.py
```
GPU extraction requires execution outside the GPU-blocking sandbox. CPU analysis runs only after extraction exits. Compatible completed work is reused. No CV, bootstrap, steering, generation, retraining, spectral analysis, reintegration or extra strength sampling was performed.
