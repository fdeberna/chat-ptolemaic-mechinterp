# Layer-localization Stage 2: implementation and bounded smoke validation

Implementation, CPU validation and the authorized smoke test are complete. **The full sweep has not been launched.** This is exploratory discovery; no semantic annotation or cutoff selection was performed.

## Design and implementation

The runner is `scripts/run_layer_localization.py`; explicit active/disabled masks are in `configs/layer_localization_stage2.json`; targeted tests are in `tests/test_layer_localization.py`. These are the only new repository code/config files. The existing controller, loaders/scripts used as references, generation preset, datasets and historical outputs were not modified.

Fourteen configurations: base, intact, and E(k)/L(k) for k=4,7,10,14,18,22. The existing eight prompts and sample IDs 0,1,2 yield 336 records. All masks cover prefill and all decoding steps. Saved L maps to actual `model.layers[L-1]`, verified both against the 196-row inventory and runtime module identity. Seven adapters belong to each block; base transformer blocks always remain active.

The loader sequence/settings are reused from the validated `run_ablation_confirmation.py`: pinned Qwen2.5-7B revision and final adapter, NF4 double quantization, FP16 base compute, FP32 LoRA factors, SDPA, one GPU instance, frozen/eval/inference mode, no offload. The controller is imported directly and its hash matches the prior numerical-validation snapshot. It was not rewritten.

The runner provides dry-run (default), smoke and explicit full modes. It validates immutable source hashes, prompt text/IDs, exact tokenization and derived seeds, stores deterministic record IDs, writes records atomically and refuses incompatible resume artifacts. Reused outputs retain original source path, checksum, run and condition IDs. New records preserve active/disabled layers and module names, token IDs/text, exact generation settings, timing, memory, cache traces and a checksummed runtime configuration. Sources and code snapshots are retained here.

Generation uses the unchanged 150-new-token cap, temperature 0.6, top-p 0.9, top-k 50, repetition penalty 1.1, no-repeat n-gram size 4 and original EOS handling. Plain prompts receive no chat template. Conditions execute serially. Read-only observer hooks check cache length and adapter flags; they are removed before state verification and never alter tensors or logits.

## Historical reuse

**96/96 outputs are compatible:** 24 each for base, intact, E(7) and L(7). Base/intact/L(7) come from `l1_7_reserved_confirmation`; E(7) comes from `l1_7_only_followup`.

Checks include historical configuration identifiers and all source hashes, identical pinned/effective protocol, historical generation script provenance, adapter hashes, selected prompts and derived seeds, exact tokenization, all-token mask scope and module lists, aggregate/per-record equality, decoded text/length/EOS integrity, and linkage to the corrected contextual review. Some review seeds are serialized as strings; explicit integer conversion confirms equality without changing any seed. The smoke additionally reproduced base and intact token-for-token on its selected prompt/seed. This is not a fresh replay of all 96 records, nor retrospective hardware attestation.

`reuse_assessment.json` and `dry_run_manifest.json` list exact sources and record status. `plan.json` is immutable. The design requires 240 new records. Two valid new smoke outputs, E(14) and L(14), are already saved under their full-design IDs; **238 new generations remain**. The smoke base/intact duplicates are retained separately as validation evidence; full mode will reference their historical outputs.

## CPU and GPU validation

Nine CPU test functions (including parameterized cases) passed using stdlib unittest: complement/boundary checks at k=0/28 and approved cutoffs; module counts/indexing; controller restoration with a PEFT-like re-enable trainability side effect; exact reuse mismatch rejection; immutable record integrity/resume; hook rejection; cache carryover/decode continuity; and identity sensitivity to seed/prompt/mask changes. The actual manifest separately verifies 336 unique IDs, 24 records per condition and the expected 96 reuse sources. No dependency versions were changed; pytest is absent from the pinned environment, so the new tests use unittest.

The bounded GPU run loaded one model on **NVIDIA GeForce RTX 3070 Laptop GPU**, using `astro_001`, sample 0, seed 470210623. All 14 masks received finite-logit forwards and exact adapter-set/count checks. Empty/intact, all-disabled/global-base, E14→other masks→E14 and exception-restored/intact comparisons were exact (maximum absolute error 0; predefined tolerance 1e-5). Normal and exceptional restoration, frozen parameters, scaling, runtime indexing and hook cleanup passed. The existing 588 linear-operation checks were not redundantly rerun; their validated unchanged controller is linked in the plan.

Exactly four full generations were performed, totaling 600 tokens. Every generation started with an empty KV cache, had complete prefill/decode trace coverage and restored adapter state. No additional short generations were used. Base and intact matched historical token IDs exactly. All output checksums and runtime-file checksums passed. A post-smoke dry-run validates resumability without loading weights.

| Condition | Generated tokens | Generation seconds |
|---|---:|---:|
| Base | 150 | 23.30 |
| Intact | 150 | 45.53 |
| E(14) | 150 | 33.88 |
| L(14) | 150 | 35.14 |

Model loading: **34.75 seconds**. Smoke elapsed after CPU planning: **179.50 seconds**. Peak allocated/reserved GPU memory: **5.605/6.090 GiB**. CUDA allocator figures exclude driver/context memory. Timings include the runner's mask/cache guards and restoration; CPU provenance/tokenizer planning is outside model-load timing.

Estimated remaining run: load + 238 × mean(E14,L14) = **2.29 hours**. Applying the observed base/intact timing envelope gives **1.55–3.02 hours**, not a confidence interval or guaranteed bound. This is one prompt/seed, all answers hit the cap, and active adapter count, EOS length and laptop thermal/power conditions can change throughput. Allow additional planning/checkpoint overhead. No monotonic scientific effect or cutoff preference is inferred from timing.

## Commands

Full sweep, **only after separate approval**; works from any directory:

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=/home/fdebe/projects/chat-ptolemaic-mechinterp/src \
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B \
/home/fdebe/projects/chat-ptolemaic-mechinterp/scripts/run_layer_localization.py --mode full
```

The same command with `--mode dry-run` verifies the plan and completed records without loading model weights. Smoke mode is deliberately one-shot and refuses an existing smoke directory to prevent accidental extra benchmark generations. Full mode skips compatible completed records and references historical outputs. A failed generation has no completed checkpoint and is retried only on a later explicit resume. Partial temporary files are not treated as completed records. Concurrent runners targeting the same output directory are unsupported; run one process.

CPU tests from the repository root:

```bash
PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B tests/test_layer_localization.py
```

## Scientific limits and unresolved decisions

No teacher-forced scoring, candidate construction, confirmation-set construction, semantic annotation, probe work, leave-window-out experiment or full sweep was performed. No blocking implementation or smoke failures remain. GPU execution required sandbox escalation because in-sandbox device access is blocked; the generation protocol was unchanged.

The eight prompts are already inspected discovery material; several share the retrograde family. Three samples are decoding realizations, not independent prompts. Reused outputs are not new replications. Retained-subset sufficiency must be evaluated against intact behavior, while intact-versus-complement contrasts measure contextual removal effects; neither establishes unique localization. Unequal set sizes and interactions remain relevant, with no additive or monotonic assumption.

Eventual evaluation must retain independent modern/premodern explanatory-frame flags, stance/motion and quality separately; suppression of modern framing is not acquisition of premodern framing. Linguistic register is a separate dimension and was not rescored in v2. No automatic semantic judge is included. Full-sweep execution and subsequent annotation require the next approval; confirmation/generalization claims remain outside this stage.

## Artifacts

- `plan.json`, `dry_run_manifest.json`: frozen design and all 336 record dispositions.
- `reuse_assessment.json`: historical checks and 96 source references.
- `cpu_validation.json`, `artifact_checks.json`: CPU tests and saved-artifact integrity.
- `smoke/mask_validation.json`, `smoke/report.json`: numerical checks and measured benchmark.
- `smoke/conditions/`: exactly four smoke outputs; `conditions/`: two reusable new outputs.
- `runtime_*.json`, `resources_*.json`: actual model configuration, loading, placement and resource provenance.
- `reconstruction/`: exact runner, tests, mask/preset configs, controller, inventory and prompt selection snapshots.
