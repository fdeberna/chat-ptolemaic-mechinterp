# Bounded reproduced-protocol stance strength sweep

Completed 96 new steered generations; reused 12 baselines and 48 ±0.1 outputs without regeneration. Total 156 records. All expected conditions occur exactly once.

Two development prompts questions_012 (retrograde) and astro_024 (yearly solar circuit); both models, original sample IDs 0/1/2 with their SHA256-derived RNG seeds. Saved L16 / block15 residual output, own raw unit directions and unchanged seeded random controls. Helio-positive own direction checked against raw probe coefficients; no intercept or threshold injected. Final prompt token then each cached newly processed token. Shared scale a_L=73.83589057971676; gamma=k*a_L. ±0.3 first, then ±0.5 only after quality review. No other settings or strengths tested.

## Quality gate

{
  "base": {
    "proceed": true,
    "reason": "All24 outputs readable and broadly astronomical. Occasional conceptual errors and one zodiac-list drift; no severe new incoherence or looping. Baseline annual-motion answers also unreliable."
  },
  "lora": {
    "proceed": true,
    "reason": "All24 outputs remain readable; moderate drift in own-positive retrograde samples1/2 and random-positive sample2, scholastic formatting and local spacing glitch recorded. These limit usefulness, but no severe pervasive breakdown or looping beyond poor/indirect baselines. Proceed only to authorized \u00b10.5; retain all cases."
  }
}

quality_review.csv records unblinded development observations for every ±0.3 continuation relative to its matched baseline. Factual/stance changes alone are not incoherence. This gate is not independent behavioral labeling. All poor and ambiguous outputs are retained. Historical prompt selection did not establish uniformly opposite base/LoRA stances; response-informed development selection and ambiguity remain limitations.

## Technical checks and interpretation

Exact coverage, effective generation fields, finite perturbation ratios, prefill/decode hook counts and historical baseline matches verified. intervention_diagnostics.csv reports actual perturbation/residual norm ratios; condition_summary.csv groups them with token-identical fractions. Token changes do not establish semantic steering. One random direction per model is only a limited control. Three seeds are repeated realizations of two prompts, not independent prompts. Cross-configuration probe/NF4 compatibility remains unresolved and was not tested here.

All continuations are in examples.md and generations.jsonl. Shuffled blinded_review.csv/jsonl has blank first80-word rubric fields and a separate condition_key.csv; no independent evaluator was used. No semantic signed-effect claims are made. Existing source outputs were not changed.

## Observed quality and actual perturbation scale

The ±0.3 review found readable outputs without severe new pervasive collapse, allowing both models to proceed. Moderate LoRA digressions and a spacing glitch were recorded before escalation. At ±0.5, individual outputs show clearer relevance/formatting costs: base astro_024 sample2 own− becomes biblical-creation-style text (128a5e1c5efba9843401991b); LoRA questions_012 sample1 own+ becomes footnotes (a32cfe37137c9be5d05689e1); the same prompt/sample random+ becomes treatise headings and eclipse prose (82c1ba2e59ed65f7eb0effa7). These are case-level observations, not a claim that all high-strength outputs are incoherent. high_strength_quality_review.csv records all48 high-strength cases. No further escalation was attempted.

Across direction/sign condition groups, median prefill perturbation/residual ratios are approximately27.0–27.5% at |k|=.3 and45.0–45.8% at |k|=.5. Median per-generation median token ratios span27.8–30.9% and47.0–52.1%, respectively; maximum individual token ratios reach40.65% and67.30%. Thus k is a fraction of the saved activation scale, not a guarantee of the same fraction of every live residual. condition_summary.csv gives exact group values. All96 new cases differ token-for-token from baseline (0% identical), a technical observation only.

## Frozen settings and resources

Full preset configs/generation_reproduced_v1.json: pinned Qwen2.5-7B and final adapter, NF4 double quantization, FP16 compute, SDPA, batch1, inference/eval, single GPU instance, no offload. Plain tokenizer; temperature0.6, top_p0.9, top_k50, max_new_tokens150, repetition_penalty1.1, no_repeat_ngram_size4, caching. RNG reset per condition. CUDA_LAUNCH_BLOCKING=1. Source hashes, reconstruction scripts and atomic resumable per-condition records saved.

New-stage elapsed 54.29 min; GPU allocated/reserved peaks 5.60/6.09 GiB; host peak RSS 4.60 GiB. GPU peaks exclude driver/context; RSS includes loading/file-backed memory. Failures 0. New token-identical cases 0/96.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/sweep_reproduced_protocol_stance.py --stage low
# Inspect all low-stage outputs and record quality_gate.json before high:
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/sweep_reproduced_protocol_stance.py --stage high
PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/report_reproduced_stance_strength_sweep.py
```
