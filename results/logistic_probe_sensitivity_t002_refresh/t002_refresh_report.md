# t=0.02 Refreshed Logistic-Probe Sensitivity

This CPU-only follow-up uses saved activations at t=0, t=0.02, and t=0.04. The scaler is fit once at t=0 and reused at every strength.

## Numerical Checks

- Probe convergence warnings: 0.
- Median gradient relative residual: 3.673e-07; max 3.423e-06.
- Median CG solve residual: 7.053e-10; max 9.925e-10.
- Tight-tolerance median displacement relative difference: 4.020e-06; max 7.303e-05.

## Accuracy Summary

- stance: refreshed median endpoint distance 0.0020; zero-extrapolated median endpoint distance 0.0486; improved 28/28 layers.
  Median u displacement relative error 0.050; median displacement cosine 0.999.
  Worst refreshed endpoint layers: L6=0.0059, L5=0.0036, L7=0.0036.
- style: refreshed median endpoint distance 0.0037; zero-extrapolated median endpoint distance 0.0425; improved 28/28 layers.
  Median u displacement relative error 0.083; median displacement cosine 0.997.
  Worst refreshed endpoint layers: L27=0.0072, L26=0.0072, L28=0.0069.

## Interpretation

This uses the observed activation change over [0.02, 0.04], so it tests the linearized probe response to that change. It does not independently validate the instantaneous activation derivative, distinguish model curvature from numerical noise, or validate cumulative integration.

## Metadata

- Thread caps: {'OMP_NUM_THREADS': '2', 'OPENBLAS_NUM_THREADS': '2', 'MKL_NUM_THREADS': '2', 'VECLIB_MAXIMUM_THREADS': '2', 'NUMEXPR_NUM_THREADS': '2'}.
- CG settings: {'rtol': 1e-09, 'atol': 1e-11, 'maxiter': 2000}.
