# Nested family threshold calibration: style, base→LoRA

Outer test-family assignments are unchanged. In each outer training partition, 25% of families (rounded up) are deterministically reserved for target-domain calibration, identically across layers. Source scaler and probe fitting exclude calibration AND test families. Only the scalar threshold is selected on LoRA calibration scores. No refit follows calibration.

Probe settings match the existing transfer implementation: StandardScaler, liblinear logistic regression C=1, balanced training-class weights, seed 0, max_iter=1000, default tol=1e-4, penalized intercept with intercept_scaling=1. Positive class is premodern. Zero and calibrated thresholds use the same newly fitted probe and exactly the same outer test rows. Prior full-outer-training probe results are not the baseline here.

Threshold candidates cover all distinct calibration-score partitions plus zero; ties favor the threshold closest to zero, then the lower threshold. Candidates and split memberships are saved. AUC uses unchanged continuous probabilities, so it is exactly identical before/after thresholding for each fitted probe. Layer results are unweighted means of four fold metrics, not pooled AUC.

## Layer means

 layer  zero_balanced_accuracy  calibrated_balanced_accuracy  paired_difference  zero_auc  calibrated_auc
     6                0.754464                      0.941964           0.187500  0.999023        0.999023
    28                0.732143                      0.965402           0.233259  0.998724        0.998724

## Fold results

 layer  fold  n_fit  n_calibration  n_test  threshold  calibration_balanced_accuracy  zero_balanced_accuracy  calibrated_balanced_accuracy  paired_difference  zero_auc  calibrated_auc  fit_iterations
     6     0     64             24      32   5.249927                       1.000000                0.750000                      0.875000           0.125000  0.996094        0.996094               9
     6     1     68             24      28   2.988775                       0.916667                0.785714                      0.928571           0.142857  1.000000        1.000000               9
     6     2     68             24      28   5.092491                       1.000000                0.857143                      0.964286           0.107143  1.000000        1.000000               9
     6     3     64             24      32   7.046384                       0.958333                0.625000                      1.000000           0.375000  1.000000        1.000000               9
    28     0     64             24      32   6.299712                       1.000000                0.812500                      1.000000           0.187500  1.000000        1.000000               9
    28     1     68             24      28   9.019929                       1.000000                0.714286                      0.964286           0.250000  1.000000        1.000000               9
    28     2     68             24      28   8.388800                       1.000000                0.714286                      0.928571           0.214286  0.994898        0.994898               9
    28     3     64             24      32   7.198646                       1.000000                0.687500                      0.968750           0.281250  1.000000        1.000000               9

Eight CPU fits only; no model loading or extraction. All fits completed without warnings. Source hashes, configuration, scores, probe/scaler parameters, threshold candidates and family membership are retained. These results describe one prespecified calibration split per outer fold; they do not establish threshold stability across alternative calibration partitions or statistical significance. The four fold differences are paired but their training sets overlap.

Reproduce with a fresh output directory using:
`PYTHONPATH=/tmp/probe-threshold-deps /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/calibrate_style_transfer_thresholds.py`
