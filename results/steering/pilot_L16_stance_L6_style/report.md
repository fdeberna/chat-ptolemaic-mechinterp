# Activation-steering feasibility and development pilot

Completed 300 unique grid conditions: 12 shared unsteered baselines and 288 steered generations; six development prompts, stance layer 16 and style layer 6, both generating models, both trained directions plus one seeded random direction per layer/model, and k = ±0.003, ±0.01. No behavioral labels have been assigned.

## Implementation and provenance

Branch: steering. No AGENTS.md instructions were found. The original extraction code selects the last non-padding token (no mean pooling). Qwen saved layer 16 is model.layers[15] output and layer 6 is model.layers[5] output: residual after attention and MLP additions, before the next block input normalization. These are not attention-submodule outputs or the final model norm. Runtime checks compare hooked tensors with hidden_states[layer] exactly for both models. Applying the learned last-token direction at newly decoded tokens is a generalization assumption, not a change of hook location.

Full-data pilot_full probe coefficients are converted w=v/scale and u=w/||w||; all four directions are finite, nonzero, dimension 3584, and exactly agree with saved raw directions. Stance positive class is heliocentric, style positive class is premodern. Intercepts and calibrated thresholds never enter steering.

One fixed base-store median activation norm per layer is shared across models/directions: layer 16 a_L=73.835891; layer 6 a_L=31.033758. Gamma=k*a_L. Directions use matched Euclidean requested perturbation norms. The fractions are development choices, not optimized values. Actual perturbation/residual norm ratios are retained per hook call, including prefill and every cached decode token.

The established working generation loading setup is pinned Qwen2.5-7B revision d149729398750b98c0af14eb82c78cfe92750796, packed NF4 with double quantization, FP16 compute/storage for base operations and FP32 LoRA parameters as loaded by PEFT, SDPA with the existing default enabled backends. The FP32 JVP wrapper is not used. Model parameters are frozen, evaluation/inference mode is active, cache is enabled, and no CPU offloading occurs. All parameters are on cuda:0. One PEFT-wrapped instance serves both conditions: disable_adapter() for base, normal active intrinsic alpha/r=2 adapter for LoRA; no merging or adapter rescaling. Adapter/tokenizer and probe/store hashes, package versions and reconstruction code are retained.

Numerical comparability limitation: original pilot_full probe/store manifests document load_in_4bit=false and dtype=auto; they do not establish a fully pinned original revision/actual dtype. This generation run uses the separately validated NF4/FP16 setup that fits 8 GB. Hook location and dimensional coordinates match, but original probe-fit arithmetic is not identical. No old activations are represented as newly matched NF4 measurements, and no probes were refitted.

Six new plain continuation prompts are saved with topics/families. No earlier generation driver or independent text-labeling rubric was found in this repository. No instruction/chat template is introduced; tokenizer equality between the adapter export and base snapshot is checked on these prompts. The overlap audit found at most three contiguous shared words with any fitting prompt. This is a lexical development-data audit, not a semantic independence guarantee.

## Numerical checks

Exactly two complete smoke decodes were run: no-hook baseline (reused in the grid) and a zero-hook verification decode. Next-token logits differed by 0, tolerance 1e-6; full greedy token lists matched exactly. The zero-hook verification is not a 301st grid condition.

At each target location for both models, only the intended final prompt token changes; other positions remain bit-identical. The requested delta is gamma*u in float32, rounded into the actual FP16 residual. Equality is checked within a dtype-derived rounding bound, not asserted as exact in finite precision. The associated raw probe-score change is checked against gamma*||w|| with a Cauchy-Schwarz error bound from the measured rounding error. The score check uses the base-trained direction for each target; it is strictly an intervention implementation check.

Maximum checked relative perturbation-vector rounding error: 0.01848; maximum raw probe-score absolute discrepancy: 0.0005298. numerical_checks.json retains expected/actual values and bounds. Normal and deliberate-exception cleanup restored hook counts; no-hook logits after removal matched exactly.

Every steered generation has one prefill hook call at the final non-padding prompt token and generated_tokens−1 cached single-token calls. The last emitted token is not forwarded again. Hook updates clone the output rather than mutate it; actual tensor/tuple output structures are preserved. All logits are checked finite.

## Resources and completion

GPU: NVIDIA GeForce RTX 3070 Laptop GPU. Peak allocated/reserved 5.60/6.09 GiB; peak host RSS 4.58 GiB. Completed grid generation compute 37.37 minutes; summed process sessions 39.23 minutes (includes loading/checks and the extra smoke validation decode). Smoke-only and full-grid processes were sequential, never simultaneous model instances. Allocator peaks exclude driver/context memory; host RSS includes file-backed/loading memory.

Total generated tokens: 28800. Conditions stopping before the 96-token cap: 0/300. Steered conditions exactly identical to their shared baseline: 264/288. These are token diagnostics, not behavioral effect labels. Actual per-token perturbation/residual norm ratios range from 0.0015971 to 0.014866.

## Behavioral inspection and limits

Blinded review rows have randomized IDs, prompt context and continuations; stance/style/coherence/relevance/repetition fields remain blank. The separate key exposes conditions and should be withheld by the review organizer. Score the continuation, not prompt content. Labels are not automated, and probe scores are never used as behavioral evidence.

A small representative selection is in selected_examples.md. The base-model smoke continuation already adopted a multiple-choice exercise format; other base continuations developed numerical problems or extraneous assumptions. The LoRA comet baseline described a comet as a cloud of vapor and attributed its disappearance to the Earth’s shadow, illustrating questionable astronomical content. These are observed development-quality problems, not assigned stance/style labels. The 96-token cap may truncate explanations. Inspect all continuations before drawing behavioral conclusions.

One random direction per model/layer is only a preliminary control. Small development prompts, greedy decoding, one numerical setup, and one random control do not support final causal conclusions. Positive probe-score changes do not establish behavioral effects; null behavioral effects do not establish causal irrelevance. No final held-out set, fitting, sensitivity analysis, dataset extraction or training was run.

## Files and reproduction

generations.jsonl / generations.csv: all conditions, prompt text, continuations, model/adapter state, direction/seed, layer, k/gamma/scale, token counts, timings and provenance. conditions/*.json are atomic checkpoints keyed by unique condition IDs. config.json pins compatible resumes; previous experiment directories are preserved. directions.npz, direction_audit.json, development_prompts.csv, numerical_checks.json, smoke.json and resource session files retain implementation evidence. token_comparison_diagnostics.csv is descriptive and does not assign behavioral labels.

```bash

PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/pilot_activation_steering.py

/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/summarize_steering_pilot.py

```

The first command requires GPU access outside the GPU-blocking sandbox. Existing compatible completed conditions are skipped. No dependency installation or upgrade was performed for this pilot.
