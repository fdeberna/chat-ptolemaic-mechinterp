# Local sensitivity decomposition

All calculations use full-data t=0 scalers, float64, C=1, summed weighted loss, L2 regularization including the intercept, and intercept_scaling=1. No damping. Layers are processed sequentially with at most two numerical threads.

## Numerical accuracy

Maximum starting optimality relative residual: 1.023e-07.
Maximum CG relative residual: 9.989e-10; nonzero CG statuses: 0.
Maximum decomposition identity relative error: 5.977e-16.
Maximum finite-difference forcing verification relative error: 1.035e-08.
Compatible prior fits reused: 0/56.

## Derivative and response stability

Pairwise ratios are left/right; relative differences use the right vector norm. Near-zero vectors are flagged; no derivative estimates are averaged.
- stance, D: pairwise cosine median/min 0.529/0.220; right-normalized relative difference median/max 0.969/1.897.
- stance, r: pairwise cosine median/min 0.661/-0.181; right-normalized relative difference median/max 0.862/1.991.
- stance, w_dot: pairwise cosine median/min 0.503/0.165; right-normalized relative difference median/max 0.966/2.501.
- stance, u_dot: pairwise cosine median/min 0.502/0.162; right-normalized relative difference median/max 0.966/2.504.
- style, D: pairwise cosine median/min 0.529/0.220; right-normalized relative difference median/max 0.969/1.897.
- style, r: pairwise cosine median/min 0.781/-0.249; right-normalized relative difference median/max 0.698/2.086.
- style, w_dot: pairwise cosine median/min 0.566/0.138; right-normalized relative difference median/max 0.964/1.457.
- style, u_dot: pairwise cosine median/min 0.562/0.139; right-normalized relative difference median/max 0.964/1.461.

## Layer profiles

The following late/early ratios compare mean values on layers 20–28 and 1–8 within each estimate. This is descriptive, conditional on different base scalers at each layer.
- stance, r_norm: D01=1.558; D02=1.619; D04=1.480; Dsecond=1.480. Direction of depth contrast agrees across estimates: True.
- stance, raw_weight_gain: D01=0.048; D02=0.052; D04=0.063; Dsecond=0.045. Direction of depth contrast agrees across estimates: True.
- stance, perpendicular_fraction: D01=1.001; D02=1.001; D04=1.002; Dsecond=1.000. Direction of depth contrast agrees across estimates: True.
- stance, inverse_weight_norm: D01=13.933; D02=13.933; D04=13.933; Dsecond=13.933. Direction of depth contrast agrees across estimates: True.
- stance, angular_speed: D01=1.377; D02=1.421; D04=1.495; Dsecond=1.350. Direction of depth contrast agrees across estimates: True.
- style, r_norm: D01=3.129; D02=1.356; D04=2.744; Dsecond=3.673. Direction of depth contrast agrees across estimates: True.
- style, raw_weight_gain: D01=0.045; D02=0.080; D04=0.047; Dsecond=0.037. Direction of depth contrast agrees across estimates: True.
- style, perpendicular_fraction: D01=0.986; D02=0.980; D04=0.962; Dsecond=0.993. Direction of depth contrast agrees across estimates: True.
- style, inverse_weight_norm: D01=12.883; D02=12.883; D04=12.883; Dsecond=12.883. Direction of depth contrast agrees across estimates: True.
- style, angular_speed: D01=1.989; D02=1.684; D04=1.883; Dsecond=1.999. Direction of depth contrast agrees across estimates: True.

## Interpretation

Numerical adequacy screen (optimality <1e-6, solves <1e-8, CG success): True. These thresholds are numerical screens, not scientific significance tests.
Angular-response agreement screen (all pair cosines >0.95 and differences <0.2): False.
Instantaneous interpretation is not supported when estimates disagree. Results then remain responses to the specified finite intervals; even agreement on these four estimates would not establish convergence as the interval shrinks to zero.
r is a probe-gradient perturbation, not a probe-independent LoRA magnitude. Response gain depends jointly on curvature and forcing alignment. Perpendicular fraction and inverse weight norm are separate factors. Norms depend on coordinates and objective normalization.
No causal percentages are assigned to gradient versus Hessian, and no t=1 extrapolation is made. No new extraction or environment changes are launched.
