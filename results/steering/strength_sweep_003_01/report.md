# Steering strength sweep: development pilot

Completed 78 conditions: six fresh shared baselines and 72 steered generations. Three prompts were fixed in config.json/prompts.csv before inference: daily sunrise/sunset, lunar phases, seasonal daylight. Their wording requests explanations and contains no arithmetic task. The base model sometimes introduces arithmetic anyway. All previous results remain unchanged.

## Method and quality gate

Reused the exact validated residual hook (hash checked), layer mapping (stance block 15 output / saved L16; style block 5 output / saved L6), final-prompt-token plus cached-new-token policy, packed NF4/FP16 SDPA setup, adapter, tokenizer, base revision, own raw full-data probe unit directions and seeded random controls. No cross-model directions, refitting, extraction, dependency changes or additional layers. Shared a_L values remain L16=73.83589058 and L6=31.03375833; gamma=k*a_L. All parameters are frozen on cuda:0 with no offloading, one model instance per sequential stage process. Intercepts and thresholds are not steering vectors.

Six baselines are fresh because the new prompt texts do not match earlier conditions. Each is reused unchanged across targets/directions/strengths in this run. Original pilot_full probes were fitted on non-quantized activations; the generation arithmetic remains the established quantized pilot setup. This numerical mismatch remains a limitation.

All 48 ±0.03 continuations were read in full (identical strings grouped with all condition IDs) before quality_gate.json was committed and before any ±0.1 generation. Quality review concerns coherence, relevance and repetition, not stance/style classification. Gates are per generating model/target and cover both own and random directions. These are informal development judgments, not validated independent ratings.

- base / stance: proceeded. All 12 low-strength outputs read. Continuations remain intelligible and on topic relative to baselines, with no substantial new repetitive collapse. Baselines already include an inaccurate/repetitive sunrise explanation and an unrequested lunar arithmetic task; several steered cases switch to explanatory text. Usable only for limited development comparisons, not factual correctness or behavioral validation.

- base / style: proceeded. All 12 low-strength outputs read. Sunrise unchanged; lunar cases vary between the baseline arithmetic task and on-topic prose; seasonal prose remains comparable to the already repetitive baseline. No substantial additional coherence/relevance/repetition deterioration attributable to this strength. Proceed with documented baseline quality limitations.

- lora / stance: stopped escalation. All 12 low-strength outputs read. Lunar outputs repeatedly loop the same illuminated-Moon sentences; sunrise becomes an incoherent recursive wind/water explanation; seasonal outputs repeat a question/answer chain. These defects already occur in the unsteered baselines, so steering-induced deterioration is not established. The set is not usable enough for escalation; stop both signs at ±0.03.

- lora / style: stopped escalation. All 12 low-strength outputs read. Persistent lunar sentence loops and incoherent sunrise chains occur in both own-direction and random-control cases, largely inherited from baseline. No claim that steering caused the defects; fail the usable-quality prerequisite and stop escalation at ±0.03.

## Distribution changes and output identity

KL is KL(p_unsteered || p_steered) in nats, evaluated from first-forward logits on the identical original prompt token IDs. Unsteered means the same generating model with no hook, including active LoRA for LoRA comparisons. Float64 log-softmax/norm calculations are used. Both top-five token lists and their union probabilities are saved; argmax flags compare these same-prefix distributions, not later diverged generation prefixes. Full FP32-valued logits are retained in per-condition NPZ files. An independent CPU logsumexp calculation reproduced every KL value.

 abs_k  conditions  identical  fraction_identical  argmax_changes   min_kl  median_kl   max_kl  min_ratio  max_ratio
  0.03          48         30            0.625000               0 0.000006   0.000046 0.000298   0.018437   0.041347
  0.10          24          8            0.333333               0 0.000060   0.000730 0.003255   0.061459   0.138494

summary.csv separates model, target, direction and signed k; metrics.csv retains every prompt/condition; top_token_probabilities.csv retains token IDs/text and both probabilities. Actual perturbation/residual norm ratios cover all processed tokens; prefill ratios are separately reported. Ratios vary because current residual norms differ from the fixed saved-base median scale and updates round into FP16.

## Quality observations

- All 48 low-strength and all 24 permitted high-strength continuations were read in full, grouping identical strings with all condition IDs. This was an informal development-quality review, not an independent validated evaluator.

- The base sunrise continuation repeats a question and incorrectly invokes elliptical Earth rotation; own steering leaves it unchanged even at ±0.1. A random stance control changes the explanation, but includes questionable content.

- The base lunar baseline introduces an unrequested arithmetic exercise despite neutral explanatory wording. Steering sometimes switches it to prose or a question about orbits; both own and random directions can do this. Format changes do not establish intended stance/style effects.

- Base seasonal continuations are mostly on topic but repeat or contradict axial-tilt statements and are truncated at 96 tokens. Some variants become structured explanatory prose. At ±0.1 negative own style repeats an angle question; this is documented, not a reason to escalate further.

- LoRA lunar continuations repeat illumination sentences throughout most of the output; sunrise continuations form incoherent wind/water explanatory chains; seasonal continuations recursively repeat why-questions. These defects already occur in corresponding unsteered baselines. Both LoRA targets failed the usable-quality prerequisite, so no ±0.1 LoRA conditions were generated. This is not evidence of steering-induced quality deterioration.

- No reliable sign-dependent behavioral conclusion is established. The retained token/distribution diagnostics demonstrate numerical response, while one random control and three development prompts are insufficient for causal inference.

Changed tokens, KL or argmax changes do not establish successful stance/style steering. Random controls can also change outputs. No probe scores are used as behavioral evidence, and no automated stance/style labels are supplied. One random control per model/layer and three development prompts do not establish causality or generalization. No strengths beyond ±0.1 were run.

## Resources and files

Summed stage elapsed time 10.37 minutes; generation compute 8.62 minutes. Peak GPU allocation/reservation 5.60/6.09 GiB; peak host RSS 4.59 GiB. Allocator peaks exclude driver memory; RSS includes loading/file-backed memory. 78/78 outputs reached the 96-token cap. Failure records: 0.

conditions/*.json and prefill_logits/*.npz are committed incrementally with unique IDs and hashes. Compatible conditions are skipped on resumption. Config, source hashes, code snapshots, low-strength quality gate and resource session logs are retained. generations.jsonl/CSV contain all continuations; examples.md contains baseline/negative/positive examples for every model/prompt, both targets at their largest tested strengths.

```bash
PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/sweep_activation_steering.py --stage low
# Read all low-strength continuations; preserve/create quality_gate.json before high stage.
PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/sweep_activation_steering.py --stage high
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/summarize_steering_sweep.py
```

GPU stage commands require access outside the GPU-blocking sandbox. Existing recorded gate decisions and completed conditions support exact resumption. No open-ended strength escalation was performed.
