# Full-strength sampled-path probe sensitivity

This tracks regularized full-data probe optima along a sampled, piecewise-linear activation path. Numerical substeps are not model samples. References after t=0 never reset or correct integration.

## Activation series

A separate NF4/double-quantized, FP16-compute GPU series was regenerated at all 14 strengths. The old unquantized activations were not mixed into this analysis. Endpoint differences in the resource pilot are material; these results describe this new quantized model series.
Series: `20e6988c9318657b481c559791b8a8647bd5c1f602757cfccea55fe1c8af5d1e`. Source/configuration identifiers are in run_metadata.json.

## Objective and coordinates

Fixed full-data t=0 scaler per layer; float64 analysis; liblinear C=1, summed class-weighted logistic loss plus 0.5||beta||², including penalized intercept with intercept_scaling=1. Weights are fixed across t. beta=(v,c); raw w=v/scale and b=c−w·mean. No damping or dense Hessians. Response gain depends on curvature AND forcing alignment; raw gain includes scaler conversion. Cross-layer comparisons are conditional on different base scalers. No causal percentages.

## Accuracy and numerical refinement

Maximum reference gradient residual: 1.680e-07; maximum solve residual: 1.000e-09; CG failures: 0.
Maximum decomposition identity relative error: 5.716e-16.
Each refinement restarts only at the t=0 reference. Practical screens are maximum relative direction error ≤2%, successive knot trajectory change ≤2%, path-length change at every knot ≤2%, and maximum scalar-profile change at common evaluations (including both sides of kinks) ≤5%. These are not significance thresholds.
Selected substep counts: {16: 1, 32: 14, 64: 41}.
Cases not meeting all screens at the 64-substep cap: ['stance L6', 'stance L16', 'stance L28', 'stance L2', 'stance L3', 'stance L7', 'stance L15', 'stance L20', 'stance L21', 'stance L22', 'stance L23', 'stance L24', 'stance L25', 'stance L26', 'stance L27'].
Path length uses left-rectangle quadrature at the same evaluations as Euler. Both incoming and outgoing slopes are retained at kinks. Refinement CSVs preserve scalar trajectories; binary files retain the selected complete no-reset trajectory only.

## Reference-state decomposition checks

- r_norm: integrated/reference one-sided relative difference median/max 0.00299/0.231 (reference denominator).
- raw_weight_gain: integrated/reference one-sided relative difference median/max 0.00275/0.295 (reference denominator).
- perpendicular_fraction: integrated/reference one-sided relative difference median/max 1.05e-05/0.000407 (reference denominator).
- weight_norm: integrated/reference one-sided relative difference median/max 0.000559/0.00266 (reference denominator).
- inverse_weight_norm: integrated/reference one-sided relative difference median/max 0.000559/0.00265 (reference denominator).
- angular_speed: integrated/reference one-sided relative difference median/max 0.00329/0.023 (reference denominator).
- r: integrated/reference cosine median/min 1.0000/0.9458.
- beta_dot: integrated/reference cosine median/min 1.0000/0.9992.
- raw_w_dot: integrated/reference cosine median/min 1.0000/0.9993.
- u_dot: integrated/reference cosine median/min 1.0000/0.9993.

## Descriptive depth/task patterns

- stance: endpoint reference angle range 0.332–1.160 rad; integrated path length range 0.375–2.353 rad; Θ/S range 0.489–0.905.
  endpoint_reference_Theta: early/late layer means 0.544/1.105 rad.
  endpoint_S: early/late layer means 0.712/2.123 rad.
- style: endpoint reference angle range 0.458–1.301 rad; integrated path length range 0.529–2.458 rad; Θ/S range 0.519–0.866.
  endpoint_reference_Theta: early/late layer means 0.739/1.275 rad.
  endpoint_S: early/late layer means 0.978/2.340 rad.

## Limits and possible later checks

Endpoint agreement establishes coefficient tracking for the constructed activation path, not fidelity of its interior to actual model activations. Large path-length excess reflects bending and/or backtracking, not exclusively cancellation. Endpoint agreement alone does not validate path length or local profiles; use the separate refinement results.
Candidate actual midpoint-validation intervals (largest sampled-path angular speeds): [(0.04, 0.1), (0.1, 0.2), (0.01, 0.02)]. No midpoints or transformer Jacobians were extracted in this pass.

## Resources and reproduction

Analysis elapsed 1047.0 s; peak process RAM 0.96 GiB. One CPU process, at most two BLAS/OpenMP threads. Extraction resources are recorded separately in ../extraction_resources.json.
```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/extract_full_strength_series.py
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/analyze_full_strength_sensitivity.py
```
GPU extraction requires execution outside the GPU-blocking sandbox. Analysis is CPU-only. Both commands resume compatible completed work; incomplete CPU cases restart at t=0.

## Final acceptance counts and limitations

The 2% direction screen and sensitivity-profile stability are distinct. The following counts apply to the selected, bounded refinements, without claiming convergence beyond the cap.
Maximum predicted-state gradient residual: 4.166e-02. Predicted states are not optimizer-corrected; their nonzero optimality residual is reported separately from reference-fit accuracy and CG solve accuracy.
Reference convergence warnings: 0.
- stance: direction target 21/28; successive trajectory agreement 22/28; path-length stability 28/28; all-factor profile stability 13/28.
  Maximum relative direction error: 3.09%. Direction failures: [6, 23, 24, 25, 26, 27, 28].
  Maximum path-length refinement change: 1.26%; maximum scalar-profile refinement change: 27.04%.
- style: direction target 28/28; successive trajectory agreement 28/28; path-length stability 28/28; all-factor profile stability 28/28.
  Maximum relative direction error: 1.83%. Direction failures: [].
  Maximum path-length refinement change: 0.98%; maximum scalar-profile refinement change: 3.62%.

Unstable factors are retained and flagged. Numerical path length can be substantially more stable than individual forcing/gain factors; neither endpoint agreement nor stable angular speed makes those factors independently reliable.
Total CPU analysis elapsed across the representative and extension sessions: 20.24 min; peak RAM 0.96 GiB. GPU use for analysis: none.
No work beyond 64 substeps or beyond the specified activation grid was launched.

## Representative endpoint geometry

| Task | Layer | Integrated S (rad) | Integrated Θ (rad) | Θ/S | Reference Θ (rad) |
|---|---:|---:|---:|---:|---:|
| stance | 6 | 1.0333 | 0.6659 | 0.6444 | 0.6679 |
| stance | 16 | 1.7343 | 0.9836 | 0.5671 | 0.9910 |
| stance | 28 | 2.3534 | 1.1504 | 0.4888 | 1.1603 |
| style | 6 | 1.3458 | 0.8986 | 0.6677 | 0.9012 |
| style | 16 | 1.9717 | 1.1957 | 0.6064 | 1.2007 |
| style | 28 | 2.3297 | 1.2100 | 0.5194 | 1.2137 |
