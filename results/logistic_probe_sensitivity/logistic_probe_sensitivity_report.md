# Logistic-Probe Local Sensitivity Validation

This experiment tests activation-change -> optimal-probe-change sensitivity. Activation derivatives are estimated by finite differences from new forward passes, not from transformer Jacobians. Agreement validates the local formula implementation; explaining accumulation with depth remains a subsequent analysis.

## Setup

- Strengths analyzed: [0.0, 0.01, 0.02, 0.04].
- Layer 0 was excluded from direction analysis; the previous scaler diagnostic reported near-zero layer-0 norms and excluded layer 0 from summary interpretation.
- Fixed scaler: fitted on full-data t=0 activations per target/layer and reused for all t.
- Logistic objective matched to sklearn/liblinear: penalized intercept, default C=1.0, and class weights folded into the data-loss weights.

## Endpoint And Tokenizer Checks

- Base-vs-adapter tokenizer prompt mismatches: 0.
- t=0 vs saved base: max abs activation diff 0.000e+00, RMS diff 0.000e+00.
- t=1 vs saved lora: max abs activation diff 0.000e+00, RMS diff 0.000e+00.

## Numerical Reliability

- Probe convergence warnings: 0.
- Median gradient relative residual: 6.631e-03; max 2.921e-02.
- Median CG solve residual: 6.761e-10; max 9.983e-10.
- Tight-tolerance median displacement relative difference: 1.772e-02; max 1.031e-01.

## Local Prediction Accuracy

- stance forward_0p01: median u-displacement cosine 0.538, median relative error 1.407; at t=0.04 median relative error 1.857.
- stance forward_0p02: median u-displacement cosine 0.689, median relative error 0.833; at t=0.04 median relative error 0.924.
- stance second_order_0p01_0p02: median u-displacement cosine 0.307, median relative error 2.814; at t=0.04 median relative error 3.478.
- style forward_0p01: median u-displacement cosine 0.594, median relative error 1.167; at t=0.04 median relative error 1.251.
- style forward_0p02: median u-displacement cosine 0.764, median relative error 0.676; at t=0.04 median relative error 0.676.
- style second_order_0p01_0p02: median u-displacement cosine 0.327, median relative error 2.203; at t=0.04 median relative error 2.351.

## Finite-Step Nonlinearity

- stance: median u relative error by t using forward_0p01 derivative: 0.01: 0.031, 0.02: 1.407, 0.04: 1.857.
- style: median u relative error by t using forward_0p01 derivative: 0.01: 0.037, 0.02: 1.236, 0.04: 1.251.

## Activation-Derivative Stability

- stance: median pairwise derivative-estimate cosine 0.550; median relative difference 0.966.
- style: median pairwise derivative-estimate cosine 0.550; median relative difference 0.966.
