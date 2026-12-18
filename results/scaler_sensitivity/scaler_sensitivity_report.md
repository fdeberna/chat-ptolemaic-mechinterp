# Scaler Sensitivity Diagnostic

This endpoint diagnostic uses only saved alpha=0 base and alpha=1 LoRA activations. It does not extract new activations, modify model weights, perform steering, or test the analytical derivative.

## Method Checks

- Prompt-level rows: 120.
- Template families: 30.
- Existing family-grouped fold definitions were loaded from saved fold metrics and reused.
- Label orientation was required to be stance geocentric=0/heliocentric=1 and style modern=0/premodern=1.
- Raw-coordinate scores `w h + b` were checked against standardized-pipeline decision scores for every full-data and grouped-CV fit.
- Full-data A and C fits were checked against existing saved full-data probe artifacts.

## Full-Data Geometry

- stance: mean fixed-scaler base-to-LoRA divergence 0.346; mean refit-scaler divergence 0.359; mean direct B-vs-C divergence 0.030; mean refit-minus-fixed divergence 0.013.
- stance: scaler choice mattered most at layer 28, where refit-minus-fixed divergence was 0.027.
- stance: fixed-scaler depth trend persists descriptively: early-layer mean divergence 0.141, late-layer mean divergence 0.475.
- style: mean fixed-scaler base-to-LoRA divergence 0.474; mean refit-scaler divergence 0.462; mean direct B-vs-C divergence 0.055; mean refit-minus-fixed divergence -0.012.
- style: scaler choice mattered most at layer 5, where refit-minus-fixed divergence was -0.033.
- style: fixed-scaler depth trend persists descriptively: early-layer mean divergence 0.244, late-layer mean divergence 0.632.

## Predictive Performance

- stance A_base_base_scaler: mean held-out balanced accuracy 0.762; mean ROC AUC 0.854 across layers.
- stance B_lora_base_scaler: mean held-out balanced accuracy 0.760; mean ROC AUC 0.843 across layers.
- stance C_lora_lora_scaler: mean held-out balanced accuracy 0.763; mean ROC AUC 0.847 across layers.
- style A_base_base_scaler: mean held-out balanced accuracy 0.936; mean ROC AUC 0.977 across layers.
- style B_lora_base_scaler: mean held-out balanced accuracy 0.952; mean ROC AUC 0.976 across layers.
- style C_lora_lora_scaler: mean held-out balanced accuracy 0.954; mean ROC AUC 0.975 across layers.

## Validation Summary

- Raw-score checks failed: 0.
- Near-zero full-data norms: 6.
- Convergence warnings are recorded per fit in the CSV outputs.
- Fixed scaling still imposes an anisotropic raw-coordinate penalty; this diagnostic only holds that penalty fixed between base and LoRA within each layer.
- Endpoint agreement does not establish agreement at intermediate alpha.
