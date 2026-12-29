# Early-adapter timing: operational report

Completed 48 new continuations: eight inspected prompts × three exact historical
sample IDs × prompt-only/decode-only. This is exploratory follow-up. Framing is
primary; stance, Earth motion and quality await separate judgments. No outputs
were scored, selected by success or interpreted behaviorally.

## Boundary and implementation

All 147 L8–28 adapter modules (zero-based blocks 7–27) remain disabled; every base
transformer block operates. The 49 L1–7 modules (blocks 0–6) toggle together with
unchanged trained scaling. Prompt-only is ON for full-prompt prefill, OFF for all
subsequent forwards. Decode-only is OFF for prefill, ON for subsequent forwards.
Prefill supplies both the prompt KV cache and the logits that sample the FIRST
answer token. The state changes immediately before the next forward, which
processes that sampled token and predicts the second answer token. Cache identity
and storage are preserved across the switch, then token caches append normally.
This experiment does not isolate cache effects from first-token effects.
Conditions with no decode forward: 0; details
are in verification.json. No forward is added after EOS.

The unchanged model.generate path retains logits processors, sampling and stopping.
No custom sampling loop was used. Hooks only schedule adapter state and collect
small metadata; hooks are removed and the original state restored in finally.
One frozen model instance, batch1, inference mode, CUDA-only NF4 double-quantized
FP16 base/FP32 adapter, SDPA, pinned Qwen2.5-7B and existing adapter are unchanged.
Sampling remains T0.6/top_p0.9/top_k50/max_new_tokens150, repetition_penalty1.1,
no_repeat_ngram_size4, EOS/PAD151643, plain tokenization. RNGs reset each condition.

## Validation and reference compatibility

Four bounded constant-schedule checks (two fixed prompt/sample pairs, OFF/ON)
matched ALL token IDs from saved base and early-only references exactly. For both
pairs, the prompt-only/constant-ON and decode-only/constant-OFF prefill logit hashes
and first sampled tokens matched exactly. Those four timing-condition outputs
count toward the 48. The remaining grid started only after validation passed.

All 48 first sampled tokens also matched their saved same-prefill reference.
Every forward checked expected prefill/decode inputs, early/later module counts,
trained scaling, cache continuity and all 28 layer cache lengths. Switching
preserved Python/NumPy/Torch/CUDA sampling RNG state and cache storage. Each decode
input matched the preceding sampled token. Cleanup on an intentional exception
was checked without a forward; normal and exception paths restore adapter state.
No residual-stream steering hooks were installed.

References matched prompt/sample/seed, input tokens, preset, effective generation
settings and source hashes. All reference files and annotations retain their
hashes. comparison_index.csv links the four primary conditions by 24 prompt/sample
pairs, with intact and later-only contextual links. No reference generations were
replaced. Validation records and per-condition traces provide compact provenance.

## Resources and reproduction

Elapsed 23.54 minutes including loading, validation
and generation; GPU allocated/reserved peaks 5.60/
6.09 GiB; host RSS 4.54 GiB.
Recorded failures: 0. GPU peaks exclude context/driver memory;
host RSS includes loading/file-backed memory. Per-output timings are saved.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_timing.py
python -B scripts/report_ablation_timing.py
```

Compatible checkpoints are resumable; the validation gate must pass before the grid.
The frozen timing_protocol.md and prompt_selection.json specify the design/seeds.
Manifest, source hashes, reconstruction copies, inventory and traces preserve the run.

## Blinded evaluator package

Pass ONLY review_protocol.md, review_schema.json and blinded_review.jsonl to a
separate evaluator. The package contains only the 48 NEW outputs, shuffled with
fresh opaque IDs and blank fields. Keep condition_key.csv, comparison_index.csv,
this report and phase metadata private. Request blinded_review_scored.jsonl with
IDs/text preserved and prior exposure disclosed. The copied scoring protocol/schema
are byte-identical to the reserved-prompt versions, retaining both prefix and full
answer judgments. Its legacy opening mentions 72 answers; this package has 48.
No scoring rule has changed. Stop here until scoring is supplied.
