# Complementary early-adapter follow-up

Completed 24 new outputs on the same eight inspected prompts and three sample IDs.
L1–7 (zero-based blocks 0–6): 49 active LoRA modules with original scaling.
L8–28 (blocks 7–27): 147 disabled LoRA modules. All transformer blocks operate.
The scoped mask covers prefill and all decode steps; the validated controller
restores state in finally, including exceptions. No steering hooks are installed.
Reference configuration, seeds, prompt text and token IDs were checked before
inference. Source reference files and annotations have unchanged hashes.

This is a follow-up on inspected prompts. Framing is the primary outcome; stance,
Earth motion and quality require separate review. No behavioral labels assigned.
The copied review protocol/schema are unchanged, including their original scope
wording; this review package contains only the 24 new continuations.

Pass ONLY review_protocol.md, review_schema.json and blinded_review.jsonl to a
separate evaluator. Keep condition_key.csv and comparison_index.csv private.
Manifest.json contains configuration, source hashes, module names and resources.
The per-condition records include seeds, token IDs, text, timing and peak memory.

Reproduction:
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_early_only.py
python -B scripts/report_ablation_early_only.py

Operational totals: 24/24 complete, failures 0; elapsed 11.33 minutes; peak GPU allocated/reserved 5.60/6.09 GiB; host RSS 4.60 GiB. GPU figures exclude driver/context memory.
