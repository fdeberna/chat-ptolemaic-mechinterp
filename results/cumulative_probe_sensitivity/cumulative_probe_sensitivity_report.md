# Cumulative Probe-Sensitivity Integration

This tests numerical tracking of the probe optimum along the constructed piecewise-linear activation path through saved strengths 0, 0.01, 0.02, and 0.04.

## Final t=0.04 Error

- stance: median final direction distance by substeps: 1=0.002355, 2=0.001189, 4=0.0007115, 8=0.0005376.
  Median/max final relative direction error by substeps: 1=0.04141/0.04141, 2=0.0209/0.0209, 4=0.0132/0.03495, 8=0.01414/0.01749.
  Worst current rows: L16 1x=0.04141, L2 4x=0.03495, L6 4x=0.0285, L1 4x=0.02846, L3 4x=0.02242.
  Median relative errors do not monotonically decrease with refinement on completed rows.
  CG failures: 0; max solve residual 9.996e-10; near-zero movement denominators: 0.
- style: median final direction distance by substeps: 1=0.003707, 2=0.00182, 4=0.001225, 8=0.0007575.
  Median/max final relative direction error by substeps: 1=0.05367/0.05367, 2=0.02635/0.02635, 4=0.01611/0.0328, 8=0.01211/0.01645.
  Worst current rows: L16 1x=0.05367, L3 4x=0.0328, L5 4x=0.03108, L4 4x=0.03108, L1 4x=0.02676.
  Median relative errors decrease with refinement on completed rows.
  CG failures: 0; max solve residual 9.996e-10; near-zero movement denominators: 0.

## Interpretation

Refining substeps improves integration of this constructed path when errors decrease. It does not establish the actual model trajectory between saved strengths and should not be described as an explanation of LoRA-induced rotation.
