# Stage 3B: fixed seven-block LoRA ablations

Completed: 48 new generations and 24 unchanged Stage 3A base/intact references,
72 comparison records. Four development prompts × three historical sample IDs ×
four groups: saved L1–7, L8–14, L15–21, L22–28 (decoder indices 0–6, 7–13,
14–20, 21–27). Each group disables 49 LoRA modules, on every prompt and decode
token, using the Step 2 validated scoped controller. Adapter state restoration
and absence of residual-stream steering hooks were checked after every generation.
No Stage 3C suffix ablations or reserved prompts were run.

## Rationale and interpretation

Stage 3A showed no clear stance recovery after single-layer ablation, with many
unclear stance labels, while premodern style largely persisted. This predefined
group test examines whether removing a larger set of adapter contributions changes
that pattern. Style is the primary interpretable outcome; stance, separate Earth
rotation/revolution claims, and quality must be evaluated separately. Omission is
not denial; historical vocabulary is not necessarily endorsed geocentrism.

No behavioral labels or efficacy conclusions are assigned here. All outputs,
including poor and ambiguous ones, are retained in examples.md. The shuffled
blinded_review.jsonl uses the unchanged first-80-word rubric, with full-continuation
quality fields, and blank labels for independent review. condition_key.csv is
separate. The generating session is not claimed to be blinded. The 24 reused
references are not new evidence. Three decoding realizations are not three
independent prompts. Group effects need not equal sums of individual layer effects.
One group reverting toward base would not identify a unique stored mechanism.
Review this stage before considering any further experiment.

## Configuration and validation

Frozen Qwen2.5-7B revision d149729398750b98c0af14eb82c78cfe92750796,
existing final adapter, NF4 double quantization, FP16 base compute, FP32 adapter
parameters, SDPA, CUDA only, one model instance, batch 1, inference mode, fresh
KV cache per call. Sampling temperature 0.6, top_p 0.9, top_k 50, max_new_tokens
150, repetition_penalty 1.1, no_repeat_ngram_size 4. Plain text tokenization,
EOS/PAD 151643, and historical derived seeds are unchanged; RNGs reset each call.
Full effective settings and source hashes accompany the records.

The four groups partition all 196 adapter modules. Coverage, exact module lists,
paired input tokens/settings/seeds, source hashes and unique condition IDs are
validated. References preserve their original tokens, text, IDs, metadata and
run identifiers; reused_references.json is a snapshot of the Stage 3A records.
The original results and annotations remain untouched.

Elapsed 28.54 minutes; GPU allocation/reservation peaks
5.60/6.09 GiB;
peak host RSS 4.60 GiB.
Recorded failures: 0. GPU allocator measurements exclude driver
and CUDA-context memory. Host RSS includes loading and file-backed memory. Resource
time includes loading and the new run, not the historical cost of reused references.

## Reproduction

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_stage3b.py
python -B scripts/report_ablation_stage3b.py
```

The runner resumes compatible atomic per-condition checkpoints. Preserve the
frozen preset, development_selection.json, reused_references.json,
experiment_config.json, module_inventory.csv, rubric.md, reconstruction scripts,
conditions directory, effective_generation_config.json and resource records.
Artifact locations and absolute source hashes are in experiment_config.json.
