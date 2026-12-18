# Stage3A single-layer ablation pilot

Complete:60 conditions; 54 new outputs and 6 reused references.
Four preselected, previously exposed development prompts (questions_002,
questions_004, questions_012, astro_010), three matched historical sample IDs and
five conditions: base, intact LoRA, and LoRA with L6/L16/L28 adapters disabled.
Reserved confirmation prompts were untouched. These prompts were fixed by topic
and exposure status, without new response screening; assessability remains to be
established by scoring. They retain historical question/continuation wording.

The Step2-validated scoped controller disables all seven adapter modules of each
selected block on all prompt/decode tokens, before prefill with a fresh KV cache.
Base disables all196 adapter modules, equivalent to global disabling in Step2.
Frozen NF4/FP16/SDPA loading, FP32 adapter weights, original tokenization and derived
seeds, sampling T0.6/top_p0.9/top_k50,150 tokens, repetition penalty1.1 and 4-gram
repetition constraint were retained. Each call resets RNGs. Reused references match
the frozen preset hash, input token IDs, generation config and actual seed.

Coverage, paired inputs/settings/seeds, exact disabled module sets and restoration
were checked. Original results are preserved. All continuations, including poor or
ambiguous text, are retained in examples.md and generations.jsonl. No semantic or
quality labels have been invented. Blinded review fields are blank for a separate
reviewer, with the frozen first80-word rubric and condition_key.csv kept separately.
The generating session is not claimed to be blinded. Three seeds are decoding
realizations, not independent prompts.

Elapsed 34.52min; GPU allocated/reserved peaks
5.60/6.09GiB;
host RSS 4.62GiB. GPU allocator peaks exclude
context/driver memory; host RSS includes loading/file-backed memory. Recorded
failures:0.

Stages3B and3C remain unexecuted. Review the paired base/intact references and
ablation answers for assessability, stance, separate Earth-motion claims, style
and quality before deciding whether larger groups warrant testing. A null
single-layer effect would not exclude distributed adaptation. No efficacy claim
or decision to expand is made before review.

## Reproduction

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_stage3a.py
python -B scripts/report_ablation_stage3a.py
```

The runner resumes compatible atomic checkpoints. Preserve development_selection.json,
experiment_config.json, frozen preset, rubric, reconstruction scripts, source
hashes, condition records and the original referenced baseline artifacts. The
full configuration and resource records are saved alongside this report.
