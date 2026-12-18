# Frozen-protocol development stance-steering repeat

## Frozen default

configs/generation_reproduced_v1.json is the frozen default for subsequent generation experiments, documented in configs/GENERATION_PROTOCOL.md. This runner loads the entire preset rather than recreating old defaults. It preserves the model revision, final adapter/tokenizer hashes, NF4 double quantization, FP16 compute, SDPA, sampling temperature0.6/top_p0.9/top_k50, length150, repetition_penalty1.1 and no_repeat_ngram_size4. EOS/PAD151643, no chat template, inference/eval mode, batch1, one GPU instance and no offload. CUDA_LAUNCH_BLOCKING=1 matches the successful reproduction setup. Older archived runners are not rewritten, preserving their provenance.

## Historical screen and selection

All five historical samples were inspected for ten candidate prompts under base, LoRA500 and LoRA1000:150 existing responses, without generation. screening_plan.json records the pool before inspection and its bounded amendment; historical_screened_samples.jsonl archives all screened cases and screening_notes.csv records decisions. LoRA500 is a different run/export and is historical context only, not a new steering model or a monotonic training-dose comparison.

**The strict selection objective was not met:** none of the ten screened prompts gave a clean stable five-of-five base-heliocentric versus LoRA-geocentric contrast. We did not reinterpret historical vocabulary, objections, quotations, rotation-only claims or missing answers as geocentric stance.

The two best available component-level development comparisons were selected: questions_012 (retrograde) and astro_024 (yearly solar circuit). Base retrograde answers consistently discuss Sun-centered planetary orbits; final-LoRA answers often instead give Earth-centered mechanisms or leave global stance unresolved. The yearly-circuit pair distinguishes explicit Earth-around-Sun revolution in some base answers from axial rotation/heavenly-revolution explanations in LoRA. Earth rotation alone is not heliocentrism. These are partially interpretable comparisons, not a uniformly opposite binary stance set. The full limitations are in screening_report.md.

prompt_partitions.csv reserves96 other prompts for later confirmation, excluding the ten screened prompts and six additional previously exposed replay prompts. None of the reserved prompts was generated here. Selection was response-informed development work; this is not an untouched final evaluation set.

## Controlled repeat

Two prompts × two generating models × historical sample_ids0/1/2. The first three sample IDs were fixed regardless of favorable historical answers. Actual RNG seeds are the original SHA256-derived seeds with base_seed1234, not literal seeds0/1/2. Three sampled realizations are not three independent prompts. Each call returns one sequence; the preset historical five-sample count is an outer-loop policy, and this explicitly bounded test uses three of those IDs.

Stance saved L16 / decoder block15 output, own trained raw unit direction and the existing model-specific seeded random unit control, k=−0.1/0/+0.1, gamma=k*a_L with unchanged a_L=73.83589057971676. Gamma is ±7.383589057971676. No intercept/threshold is injected. Token policy is unchanged: final prompt token during prefill, then every newly processed cached token. Raw directions and positive class heliocentric are verified against saved probe coefficients. No additional layers, strengths, adapters, seed search, fitting, training or NF4 compatibility extraction.

Completed 48 steered cases and 12 fresh baselines. **All12 fresh baselines exactly reproduce their selected historical answers.** Two zero-hook checks match their corresponding no-hook baseline token-for-token. Hook counts and finite actual perturbation ratios are verified. Each completed generation is atomically checkpointed and resumable.

## Interpretation

This repeats the technical steering test under the empirically reproduced behavioral protocol. It establishes that the new test is anchored to matching historical baselines; it does not by itself establish a semantic stance effect or prove the previous null/ambiguous result was caused by the mismatched setup. Prompt set, seed policy and several decoding settings change together relative to the earlier pilot, so individual causes cannot be isolated.

All60 continuations are in examples.md/generations.jsonl. A shuffled blinded_review.csv/jsonl and separate condition_key.csv use the prior frozen first80-generated-word rubric, including separate Earth rotation/revolution, stance/style, supporting excerpts and full-continuation quality. No separate evaluator was used: fields remain blank and the generating session is not claimed blinded. No semantic effect counts are invented. Changed words or probe scores are not semantic steering evidence. Baseline selection ambiguity remains a material limitation for interpreting any future labels.

## Resources and reproduction

Elapsed 35.86 minutes; generation/zero-check compute 34.96 minutes. Peak GPU allocation/reservation 5.60/6.09 GiB; host RSS 4.62 GiB. Allocator peaks exclude driver/context; host RSS includes loading/file-backed memory. Failures 0. Token-identical steered/baseline cases 0/48 are a technical diagnostic only.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_reproduced_protocol_stance.py
PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/report_reproduced_stance_development.py
```

GPU execution needs approved access outside the GPU-blocking sandbox. Frozen preset/source hashes and completed cases protect compatible resumption. All previous results and original source answers are preserved. No confirmation experiment was launched.
