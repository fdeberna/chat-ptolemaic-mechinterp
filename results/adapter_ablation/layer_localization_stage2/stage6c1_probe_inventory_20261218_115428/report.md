# Stage 6C.1 | Representational results inventory

## 1. Executive summary

The saved tables support a descriptive Stage 6C.2 inventory of depth profiles for both targets and both models, including bidirectional transfer and direction stability. No refits are needed. The principal limitations are a different prompt panel, different measurement targets and unquantized probe states versus quantized generation. Depth correspondence is strong at the level of state boundaries. It does not identify the block responsible for a readout. Keep analytic sensitivity in a separate supplement.

## 2. Inventory and authority

Paths below are repository-relative. The CSV indexes individual tables, arrays, manifests, reports and supporting numerical files. Filter recommended_for_stage6c2 to **yes** for six primary tables. **Secondary** identifies checks and alternative estimands. **Separate only** identifies sensitivity work. Status reflects suitability within each study, not a new freeze. Confidence concerns file association. Historical execution details have the qualifications in §7. Plots, copied code, per-prompt resume checkpoints, completion markers and intermediate JVP row caches are outside this index.

* A. The 32-prompt, eight-family `pilot` runs and smoke comparison precede `pilot_full`. The latter has the full design and matched fold records. The YAML defaults still point to pilot locations. Use saved manifests and actual output paths. `results/pilot_full_summary.md` and `stance_style_summary.csv` are derived summaries.
* B. Use the bootstrap study for reproducibility and the audited table for full-data geometry. The original cosine agrees with the audited raw-coordinate cosine to floating-point precision where defined. Standardized cosines answer a different question. The activation alignment table compares hidden vectors directly.
* C. The early unquantized studies validate local approximations. The full NF4/FP16 study supplies integrated motion. The NF4/FP32 study supplies direct instantaneous derivatives. Each is authoritative for its own computation. Bounded JVP trials are implementation checks only. The math and FP32 v2 trials cover a short and a longest prompt at t=.5 and the short prompt at zero. Prefer the completed FP32 series over earlier attempts for instantaneous quantities.

## 3. Numerical sources

| Purpose | Source under `results/` | Verified coverage |
|---|---|---|
| Within-model decoding | `probes/pilot_full/{base,lora}/{stance,style}/layer_metrics.csv` and sibling `fold_metrics.csv` | 29 means and 116 fold rows per cell |
| Transfer | `comparisons/pilot_full/cross_model_probe_transfer_layers.csv` and `cross_model_probe_transfer_folds.csv` | 232 and 928 rows including same-model baselines |
| Full-data geometry | `comparisons/pilot_full/probe_direction_similarity_audited.csv` | 58 rows, zero-norm embedding directions undefined |
| Stability | `probe_stability/alignment_gap_summary.csv`, `bootstrap_within_summary.csv`, `matched_base_lora_summary.csv`, `full_data_reference_stability.csv` | 56, 112, 56, 112 rows respectively |
| Controls | `probe_stability/regularization_sensitivity.csv`, `feature_redundancy_diagnostics.csv`, `scaler_sensitivity/scaler_sensitivity_full_data.csv` and grouped CV siblings | selected layers for C and PCA, all 29 for scaler |
| Local checks | `logistic_probe_sensitivity/sensitivity_step_results.csv`, sibling `endpoint_compatibility.csv`, `logistic_probe_sensitivity_t002_refresh/refreshed_t002_step_results.csv` | 504 step rows, two global endpoints, 56 refresh rows |
| Short integration and local gains | `cumulative_probe_sensitivity/cumulative_probe_sensitivity.csv`, `local_probe_sensitivity_decomposition/decomposition.csv` and sibling `pairwise_stability.csv` | 300 tracking rows, 224 estimates, 1,344 pair checks |
| Integrated path | `full_strength_nf4_fp16/analysis/{layer_summary,endpoint_metrics,path_metrics,refinement_summary}.csv` | 56 endpoints, 784 knot rows, 40,872 path evaluations, 56 refinement summaries |
| Instantaneous | `instantaneous_nf4_fp32_jvp/analysis/metrics.csv` | 784 unique successful target × layer × strength rows |

## 4. Provenance and methodology

### Shared inputs

`data/prompts/pilot_stance_style.jsonl` (pilot_v1) contains 120 statements in 30 template families. Each family crosses geocentric (0) and heliocentric (1) stance with modern (0) and premodern (1) style once each. Each binary class has 60 examples. I checked IDs, text, labels and families against both full activation metadata files, the five early strength stores, the 14 FP16 stores and the FP32 prompt list. These are prompt attributes. All series read the final nonpadding prompt token, one 3,584-vector per boundary, with no token averaging or generation.

`configs/extraction.yaml`, `configs/model.yaml`, `results/activations/pilot_full/{base,lora}/manifest.json` and `src/ptolemaic_mechinterp/models/loader.py` identify Qwen/Qwen2.5-7B and `../chat-ptolemaic/outputs/qwen25-7b-astronomy-qlora-run2_04212026_FINAL`. Base has no active update. The original stores used batch one, auto dtype, no 4-bit loading and float32 saved features. The early strength series used the same unquantized setup. Its saved t=0 and t=1 activation differences against pilot_full are exactly zero (max, mean absolute and RMS). See also `tokenizer_compatibility.csv`.

The FP16 strength manifests, FP32 `series_config.json` and behavioral `results/adapter_ablation/layer_localization_stage2/plan.json` record revision `d149729398750b98c0af14eb82c78cfe92750796` and adapter SHA256 `df5f659bb1cc494a5f3aad237b9a4a3e218898c8da8708c01ec428a16d17d647`. FP16 uses double-quantized NF4. Its `extraction_pilot.json` records material differences from old activations. The FP32 math-SDPA path promotes FP16-reconstructed NF4 weights for arithmetic and forward AD. It is a distinct numerical series.

### A. Separability and transfer

See `configs/probes.yaml`, `scripts/{extract_activations,train_probes,analyze_pilot_full}.py` and `src/ptolemaic_mechinterp/probes/{dataset,linear,evaluation,comparison}.py`. Four shuffled StratifiedGroupKFold splits by template_family, seed 0, hold out entire families. All four within-model fold files have zero recorded overlap. Per target and layer, fit StandardScaler and balanced L2 liblinear logistic regression on training rows (C=1, max_iter=1000, seed 0). Full-data coefficients serve geometry only. Transfer in comparison.py fits on source training families and applies the source scaler and classifier unchanged on target held-out families. The stub in linear.py is unused.

Balanced accuracy is mean binary recall across classes. ROC AUC ranks positive-class probabilities within fold. Accuracy and positive-class F1 are also saved. Layer means weight folds equally, with sample SD (ddof=1), not confidence intervals. Transfer ratios divide by source-within means with near-chance guards. Chance-corrected BA retention divides excess above .5 by source excess when positive beyond 1e-6. Same-model rows are baselines, not independent replications.

Under `results/comparisons/pilot_full/`, `frozen_score_reconstruction_style_L6_L28/` recovered held-out scores from saved coefficients for all four pairings, matching reported fold metrics within 1.12e-16. Original transient scores remain unavailable. `threshold_calibration_style_L6_L28_base_to_lora/` reserves a quarter of outer training families rounded up for LoRA threshold selection and trains on fewer source families. Its zero-threshold comparator is internal to that diagnostic.

### B. Stability

`scripts/{audit_probe_direction_similarity,analyze_probe_stability,analyze_scaler_sensitivity}.py`, `src/ptolemaic_mechinterp/probes/stability.py` and corresponding run_metadata files document the fits. Divide standardized coefficients by feature scales, omit intercept and L2-normalize with the common positive orientation. Cosine is the signed dot product. Refit on 200 family draws per target (seed 20261006 plus target index), each sampling 30 families with replacement and expanding duplicates. No fit rejections are recorded. Within each model use all 19,900 distinct replicate pairs per layer. Cross-model use 200 paired draws with the same families. Gap = (base within mean + LoRA within mean)/2 − matched cross mean. Full-fit reference stability instead compares each draw to its own model’s full-data direction.

The ci columns are empirical 2.5th and 97.5th percentiles of component similarities. Pairs share fits. No direct gap interval is supplied. Controls include 100 replicates at C=.01,.1,1,10,100 with train and out-of-bag scores (stance 16–19, style 6–8), rank/PCA at those seven depths, and base with base scaler versus LoRA with either base or own scaler using full data and saved grouped folds. Scaler divergence is one minus raw cosine.

### C. Analytic sensitivity, separate from primary evidence

The inventory identifies the generating script for each file. Core definitions are in `scripts/validate_logistic_probe_sensitivity.py`, `scripts/decompose_local_probe_sensitivity.py` (forcing), `scripts/analyze_full_strength_sensitivity.py` and `scripts/analyze_instantaneous_fp32.py`. Both full analysis run_metadata implementation hash sets match the local scripts.

Strength t multiplies the trained LoRA update throughout the network. For each layer freeze its own full-data t=0 scaler, z=(h−μ₀)/s₀. Float64 probe analysis minimizes summed balanced logistic loss plus ½‖β‖², β=(v,c), C=1 including penalized intercept at scaling 1. Raw w=v/s₀, u=w/‖w‖. At fixed β, r is the strength derivative of the standardized objective gradient including intercept. With augmented X=[z,1], X′=[z′,0], p=sigmoid(Xβ), weights a and binary y, r=X′ᵀ[a(p−y)] + Xᵀ[a p(1−p)(X′β)] elementwise inside brackets. Solve Hβ′=−r by matrix-free CG. Then w′=v′/s₀ and u′=(I−uuᵀ)w′/‖w‖.

* `r_norm` = ‖r‖. Standardized gain = ‖β′‖/‖r‖. Raw coefficient gain = ‖w′‖/‖r‖. Angular gain (`angular_gain` or FP32 `directional_gain`) = ‖u′‖/‖r‖. Angular speed = ‖u′‖ radians per unit strength. It equals forcing norm × raw gain × perpendicular fraction ‖(I−uuᵀ)w′‖/‖w′‖ × inverse weight norm. These depend on scaler and probe geometry.
* Local validation uses forward slopes .01 and .02 and second-order (−3z₀+4z₍.01₎−z₍.02₎)/.02 to predict raw and unit displacement at .01,.02,.04. Diagnostics compare cosine, norm ratio and error relative to measured displacement, and ½t²‖u′‖² against 1−u₀·uₜ. The refresh starts at .02 toward .04. Decomposition adds the .04 forward slope and compares estimates separately. Reusing a step for slope and test limits independence.
* Short Euler integration follows linear interpolation through 0,.01,.02,.04. Only four substeps per interval cover all 56 cases. One and two cover one case per target, eight cover 15 cases. Do not pool these as balanced refinements.
* Full NF4 series use those four strengths plus .1 through 1 by .1. FP16 linearly interpolates states and advances β by forward Euler without resets. `S` sums left-endpoint speed × step size, retaining one-sided evaluations at knots. Endpoint `Theta` = arccos(clipped u₀·uₜ) in radians, `D` = 1−cos(Theta). Reference angles use independent fits. Theta/S measures net angle relative to accumulated length. Fifteen stance cases missed at least one practical screen at the 64-substep cap. Carry `practical_target_met` and reference errors forward. FP32 instead uses direct scalar JVPs and independently fitted optima at every strength. Its direct_fit_rotation_angle and D are displacements from zero, with no integrated length. Numerical residuals and refinement checks do not measure sampling uncertainty.

## 5. Boundary correspondence

`src/ptolemaic_mechinterp/activations/extraction.py` enumerates returned hidden_states from zero. In the local copernicus2 Transformers source, `models/qwen2/modeling_qwen2.py` applies final norm before returning last_hidden_state and `utils/generic.py` check_model_inputs ties the last captured state to that output. `scripts/extract_full_strength_series.py` explicitly hooks embeddings, blocks at Python indices 0–26 and core.norm. Its pilot recorded zero maximum difference against returned states. `scripts/extract_instantaneous_fp32.py` uses the same hooks minus embeddings. FP32 stored array offset is native layer minus one.

Index 0 precedes block 1. Indices 1–27 are after block i and before block i+1, prior to its input norm. Index 28 follows block 28 **and final RMSNorm**. No raw post-28 state is supplied. Thus 6 reads the output of model.layers[5] entering block 7, with all upstream influences. See layer_mapping.csv for analysis-specific rows. No index isolates a single adapter effect.

## 6. Comparability limits

Use the frozen `results/adapter_ablation/layer_localization_stage2/stage6b_20261217/` report, dictionary, behavior lock and primary tables. The parent smoke report predates completion. `scripts/run_layer_localization.py` and `configs/layer_localization_stage2.json` mask seven adapters per block across prompt and decoding while preserving base blocks. NF4/FP16 generation uses FP32 LoRA, SDPA, plain prompts, 150-token cap, temperature .6, top-p .9 and top-k 50. The actual panel has three seeds despite the parent preset’s five-sample setting.

Eight stems (astro_001–003 and questions_008,010,011,013,014) × three seeds × 14 conditions give 336 answers. Four concern retrogression and one each daily motion, annual motion, Mercury/Venus and brightness. There is no matched 30-family factorial panel. Contextual v2.1 modern and premodern full-answer framing flags can both hold or both be absent. Neither is equivalent to the prompt’s binary style or astronomical stance. First-80-word measurements are separate.

Base, intact and prefix/suffix retention at cuts 4,7,10,14,18,22 support adjacent intervals 1–4,5–7,8–10,11–14,15–18,19–22,23–28 under different retained contexts. Descriptive juxtaposition by boundary or prespecified interval is defensible with side, outcome and uncertainty kept distinct. Do not assign an interval effect to each layer, treat adjacent depths as independent, infer causal use from decoding or infer internal representational nonlinearity from probability-scale behavioral nonadditivity. Matched mechanisms would require comparable prompts, labels and numerical settings, states under the masks and targeted causal tests. Single-block claims require finer interventions.

## 7. Unresolved provenance

The historical unquantized manifests do not pin exact revision, adapter bytes, resolved auto dtype or original Transformers implementation. The standard terminal-state mapping is strongly supported but historical runtime identity cannot be certified. Old Windows paths resolve by repository suffix. Script association does not recover every original CLI invocation. Structural inspection checked table keys, prompt metadata and selected recorded hashes without recomputing tensor values or checking external weights. There is no full matched Stage 6B probe panel, raw final residual, direct gap interval or full-depth calibrated transfer series in these outputs.

## 8. Recommended Stage 6C.2 inputs

Start with the six primary sources in the inventory, retaining the two targets, model identities, transfer direction, within-model baselines and component spreads. Use native 1–27 plus explicitly marked normalized 28, with embedding 0 as a diagnostic. Keep audited full-fit cosines and controls secondary. Use frozen primary/levels.csv and primary/adjacent.csv with the frozen dictionary and addendum for behavioral definitions. Reserve C for an independent methods supplement. No cross-study statistics or comparative plots were produced.
