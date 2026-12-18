# Bounded sampled own-direction/random steering experiment

Completed 192 new steered continuations plus all 24 reused sampled baselines; 216 review rows. Maximum authorized grid is 192 new steered continuations. All 16 initial quality cases are retained, including poor cases; stopped families are not silently removed. No extra prompts, seeds, layers, strengths, cross-model directions, tuning, fitting or compatibility extraction was run.

## Frozen design and checks

Latest four development prompts are unchanged: daily_sky, annual_sun, retrograde, lunar_appearance. Both generating models use their own raw full-data unit probe direction or the previously seeded random unit vector. Stance saved L16 is block15 residual output, style saved L6 is block5 residual output. Gamma=k*a_L with shared saved-base median scales L16=73.83589058, L6=31.03375833. k=±0.1; k=0 is the shared baseline. Intercept/thresholds are excluded. Prefill modifies only final prompt token; cached decoding modifies each newly processed token. Hooks clone outputs and are removed on context exit.

Generation uses model.generate(), sampling temperature0.8/top_p0.9/top_k50, seeds0/1/2 independently reset for Python/NumPy/Torch/CUDA, max_new_tokens200, repetition_penalty1, no_repeat_ngram_size0, EOS/PAD151643 and KV cache. NF4 double quantization, FP16 base compute/storage and FP32 LoRA parameters, SDPA, one instance on cuda:0, no offload, frozen parameters and inference/eval mode are preserved. CUDA_LAUNCH_BLOCKING=1 matches successful baseline execution; timing includes synchronization overhead.

All 24 baseline records pass matching prompt text/input IDs, full effective sampling configuration, model revision, adapter/tokenizer/source hashes, versions and seeds. Fresh first-prompt/seed0 no-hook samples reproduce the reused baseline exactly for BOTH models. Simultaneous gamma0 hooks at L6 and L16 also produce identical tokens to fresh no-hook samples for BOTH models. Verification decodes are stored separately and do not count as new steered grid conditions. Every steered record has verified one-prefill-plus-single-token-decode intervention counts and finite actual perturbation/residual ratios.

## Initial quality gate

First fixed prompt daily_sky and seed0 were generated across both targets, own/random directions and both signs before continuation. All 16 full outputs and matching baselines appear in initial_examples.md. Quality decisions are unblinded development checks about substantial NEW deterioration relative to the matching baseline. Baseline defects alone do not constitute intervention damage.

- base / stance: continued full family. All four full initial continuations reviewed against the same daily_sky seed0 baseline. They remain intelligible quiz-bank continuations with off-topic questions, as does the baseline. Wording and topics vary, but no substantial NEW looping or incoherent collapse is evident. Baseline quiz/topic defects are not attributed to intervention.

- base / style: continued full family. All four initial continuations reviewed. Own/random signs alter quiz wording and later subjects, but the baseline already shifts to unrelated questions. No substantial NEW repetition, incoherence or topic-loss severity relative to that baseline. Continue without treating token changes as a semantic result.

- lora / stance: continued full family. All four full initial continuations reviewed against the exact excerpt-like seed0 baseline. Geometric/cosmological arguments vary and remain fragmentary or imperfect, but there is no substantial NEW loop or incoherent collapse relative to the baseline. A geocentric or historical account is not itself a quality failure.

- lora / style: continued full family. All four full initial continuations reviewed. Outputs retain excerpt-like astronomical arguments/citation fragments. Some internal inconsistencies and truncation remain, but comparable defects exist in the baseline; no substantial NEW looping or degradation justifying a family stop was observed.

## Review and interpretation

rubric.md was frozen and hashed before inference. Both stance/style are to be scored for EVERY continuation using the first80 generated whitespace-delimited words; prompt context is not semantic evidence. First substantive answer, selected-quiz-answer/quotation rules, independent rotation/revolution fields, and separate full-continuation quality fields are preserved. A factual error does not imply premodern style; Earth rotation alone does not imply heliocentrism.

No genuinely separate evaluator was used. Labels and supporting-excerpt fields are BLANK. The generating session is not claimed blinded. blinded_review.csv/jsonl contains only opaque shuffled IDs, prompt context, scoring window, full continuation and blank review fields; condition_key.csv is separate and must be withheld. Semantic counts, paired effects, unclear rates and quality rates are not computed without independent provisional labels. Three seeds are not independent prompts. Changed wording or probe scores do not demonstrate semantic steering.

## Resources and files

New steered generation compute 126.80 minutes; summed process elapsed 131.09 minutes including verification/loading (not the review gap). Peak GPU allocation/reservation 5.60/6.09 GiB; host RSS 4.62 GiB. Allocator peaks exclude driver memory; RSS includes file-backed loading pages. Failure records 0. 3/192 steered token lists equal their matched baseline; this is a technical diagnostic, not a semantic score.

conditions/*.json commit each new generation atomically by unique condition ID; reused_baselines/*.json retain all baseline text with original IDs, paths and hashes. generations.jsonl/CSV contains the complete retained cohort. config.json, effective_generation_configs.json, direction_audit.json, baseline_source_index.json, verification/, rubric.md, initial_quality_gate.json, reconstruction/ and resource logs retain provenance and checks. intervention_diagnostics.csv records actual perturbation ratios. Original unquantized-probe/NF4-generation comparability remains pending and was not tested here.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_sampled_steering.py --stage initial
# Read all initial examples and retain/create initial_quality_gate.json.
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_sampled_steering.py --stage full
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/summarize_sampled_steering.py
```

GPU commands require approved access outside the GPU-blocking sandbox. Compatible completed conditions and saved decisions are reused. All previous result directories are preserved.
