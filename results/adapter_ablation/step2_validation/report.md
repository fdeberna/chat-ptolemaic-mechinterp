# LoRA block ablation: Step2 technical validation

**PASS.** This was a bounded implementation/technical check, not a behavioral steering experiment.

## Scope and implementation

Scoped ablate_lora_blocks disables all seven PEFT LoRA branches in each selected block with public per-module enable_adapters(False). It rejects unexpected module inventories/types, adapter variants, merged state, ranks/scales/dimensions, training mode and unfrozen parameters. Exact initial adapter flags, active adapters, scales and requires_grad states restore on normal and exceptional exits. No base weights, biases, norms or residuals are removed; no merge, requantization, residual hooks or dependency changes. Conditions apply to all tokens, starting before prefill with fresh caches.

## Results

All 7 logit equivalence/restoration checks passed; exact matches: 7/7. Logit tolerances were fixed before execution: atol=rtol=1e-5; both max absolute error and relative L2/reference-norm errors are in checks_incremental.json. Exactly196 runtime modules matched Step1. Each L6/L16/L28 condition disabled exactly7 and retained189 adapters/scales. 588 same-operation linear checks passed (exact=True); selected outputs equal their base-layer outputs and unselected outputs equal base+scaled LoRA on the identical inputs. Selected update norms are zero; unselected update norms are nonzero. No comparison assumes downstream activations stay unchanged.

Empty ablation matches intact LoRA; all196 disabled matches global adapter-disabled base. Intact logits recover after every selective condition, all/global disabling and a forced exception. Invalid duplicate/out-of-range/missing-module requests fail closed. Forced merged-state/variant mutation was not performed; those guards are code-level checks.

8 fresh-cache greedy calls ×8 tokens = 64 diagnostic tokens, all saved. Empty/intact, all-disabled/global-base, and restored/intact token sequences match. All196 modules were checked at prefill and each of7 cached token-processing steps for every call, including L6/L16/L28. The eighth generated token is not fed back because generation stops there. No extra prompt, seed, decoding search or behavioral assessment.

All parameters remain frozen; adapter states and parameter addresses/shapes/dtypes restore. Packed NF4 weights and quantization tensors have matching streamed SHA256 fingerprints before/after. Every observer hook is removed.

## Configuration and resources

Existing questions_012 prompt/sample0; exact saved input IDs and SHA256-derived seed. One PEFT-wrapped pinned Qwen2.5-7B instance; base evaluated through adapter disabling. NF4 double quantization, FP16 compute/storage, FP32 LoRA factors, SDPA, all parameters on cuda:0, batch1, inference/eval, no offload. Frozen preset hashes and library versions matched. Only the explicitly authorized diagnostic decoding override differs: greedy,8 tokens. Inactive sampling fields cleared; other generation settings retained. Elapsed142.1s; peak GPU allocated/reserved 5.60/6.09GiB; host RSS4.52GiB. GPU allocator excludes driver/context; RSS includes loading/file-backed memory.

## Limits and next boundary

These checks establish technical selective removal/restoration under the inspected configuration and this one short input. They do not establish stance/style effects, behavior on longer prompts, causal uniqueness of a block, or additive effects across blocks. No prompt selection or Step3 grid was launched. Existing steering conclusions remain unchanged.

## Artifacts and reproduction

config.json, runtime_module_inventory.json, initial/selective state snapshots, checks_incremental.json, linear_checks.csv, next_token_logits.npz, per-condition cache JSON, packed-state hashes, validation_results.json, resources.json and script/controller snapshots. No full activations or dequantized weights are saved.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/validate_lora_ablation.py --output-dir /tmp/lora-ablation-step2-fresh
```

Use a fresh destination; no overwriting or automatic retry after failure/OOM. This command reruns only this bounded technical check, not a behavioral grid.

## Measurement notes

All logit comparisons concern the final prompt position (the next-token vocabulary
vector), not every prompt position. The linear-operation checks cover all prompt
positions in that forward. Cache observers check all196 modules on the prefill
and each of seven subsequent one-token processing steps in every run.

Recorded cached-generation timings include per-module observation and repeated
frozen-parameter assertions; selective-forward timings include analytical branch
observers. They are diagnostic wall times, not an uninstrumented throughput
benchmark or a full behavioral-experiment cost estimate. Overall elapsed time
includes model loading, state hashing and checkpoint writing. No timings are used
to make scientific claims.
