# Fixed L1–7 reserved-prompt confirmation — generation report

Completed all 72 new outputs: eight prompts × three historical sample IDs × base,
intact LoRA and L1–7 ablation. No reused answers, failures: 0.
No behavioral labels or efficacy conclusions are assigned before independent review.

## Selection and scope

Frozen from reserved wording before inference: astro_001, astro_002, astro_003,
questions_014 (retrograde); questions_008 (daily motion), questions_010 (annual
motion), questions_011 (Mercury/Venus), questions_013 (planetary brightness).
Original wording is preserved, including historical register. No historical
continuations were inspected for selection; only prompt/seed metadata was read.
Four retrograde variants test wording generalization, not four independent topics.
The original partition file remains unchanged. reservation_usage.csv records these
eight consumed prompts: 88 of the original 96 remain reserved for future use.

## Implementation and checks

The Step 2 validated controller is unchanged. L1–7 disables all 49 adapter modules
in decoder blocks 0–6, on every prompt and cached decode token. Base disables all
196 adapter modules; intact disables none. Each call uses a fresh cache and resets
Python/NumPy/Torch/CUDA RNGs to the historical derived seed. Adapter state and
absence of residual steering hooks are checked before/after every generation.

One frozen PEFT model instance on CUDA, batch 1, inference mode, no offloading.
Pinned Qwen2.5-7B and final adapter from the frozen reproduced preset; NF4 double
quantization, FP16 base compute, FP32 adapter weights, SDPA. Sampling T=0.6,
top_p=0.9, top_k=50, max_new_tokens=150, repetition_penalty=1.1,
no_repeat_ngram_size=4. Plain tokenizer, EOS/PAD151643. Exact versions, source
hashes, seeds, model revision and effective settings are preserved in configs.
Coverage, IDs, exact disabled modules, paired input tokens/seeds/configs and source
hashes passed. Prior results remain unchanged. No suffixes, tuning or extra prompts.

## Resources

Elapsed 38.95 minutes including model loading;
peak allocated/reserved GPU memory 5.60/
6.09 GiB; host RSS peak
4.60 GiB. Allocator peaks exclude CUDA context
and driver memory; host RSS includes loading/file-backed memory. Per-condition
runtime and session resource records are saved. No model instances remain in the
runner after process exit.

## Independent review next

Provide ONLY review_protocol.md, review_schema.json and blinded_review.jsonl to a
reviewer without prior exposure to these outputs or conditions. Do not provide
this report, examples, condition key, old labels or manifests. Request
blinded_review_scored.jsonl with IDs/text unchanged, all fields completed, and
reviewer prior exposure disclosed. No scored file is created by this runner.
The full-answer protocol was frozen before inference; prefix judgments, late claims,
contradictions, mechanisms, answer relevance and quality remain separate.

After scoring, validate before joining by opaque ID. Report each prompt and all
poor/ambiguous outputs. Assess explicit Earth-motion claims, explanatory framing,
and sound reasoning separately. Base label agreement is not accuracy. Seeds are
not independent prompts; no population significance claims or automatic expansion.

## Artifacts and reproduction

All continuations: examples.md and generations.jsonl/csv. Paired text:
paired_comparisons.csv. Atomic checkpoints: conditions/. Review mapping:
condition_key.csv (private). Selection, consumption ledger, frozen plan/protocol,
source_manifest.json, verification.json and reconstruction/ preserve provenance.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_confirmation.py
python -B scripts/report_ablation_confirmation.py
```

Runner resumes compatible checkpoints. No generation beyond the frozen 72-condition
grid and no scoring or new judging is included in either command.
