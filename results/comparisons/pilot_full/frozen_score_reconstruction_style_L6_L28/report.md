# Frozen score reconstruction: style layers 6 and 28

Reconstructed all four source→target pairings, four recorded family folds, and 120 prompts per pairing/layer: 960 held-out scores, 32 fold evaluations. No model loading, refitting, threshold selection, or calibration.

Maximum absolute fold-metric discrepancy from original transfer CSV: 1.1102230246251565e-16. See fold_metric_comparison.csv and layer_metric_comparison.csv for all differences. The source CV fold family lists and label mappings were checked against the transfer rows. NumPy scoring applies the saved source scaler and coefficients, preserving activation-dtype rounding during standardization; class 1 is premodern, with unchanged decision threshold 0 (probability 0.5).

out_of_fold_scores.csv contains decision scores, probabilities, predictions, labels, prompt/family IDs, fold IDs, source/target IDs, and coefficient paths. manifest.json records input/source hashes and versions. Original files remain unchanged. These are reconstructed scores, not recovered original transient scores; agreement of metrics supports compatibility but cannot prove coefficient identity with the original transfer fits or recover original score bit patterns.

AUC uses continuous probabilities and is evaluated within each fold; layer summaries are unweighted fold means. This reconstruction does not validate threshold recalibration or a universal additive score shift. No thresholds were optimized. Any future threshold selection must remain inside training/validation families, leaving outer test families untouched.

Reproduce from the project root (choose a fresh output directory in the script before repeating):
`/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/reconstruct_frozen_transfer_scores.py`
