# LoRA ablation: step1 inspection

**Complete: metadata/source inspection only.** No model or tensors loaded, no
ablation implemented, no forwards, numerical checks, prompt selection or generation.

## Adapter inventory

The frozen adapter has **196 LoRA linear modules /392 A+B tensors**, exactly seven
in each of28 decoder blocks: self_attn q_proj/k_proj/v_proj/o_proj and mlp
gate_proj/up_proj/down_proj. There are **40,370,176 adapter
parameters**, stored FP32. Rank16, alpha32, intrinsic scale **2**; dropout0.05 is
inactive in evaluation mode. bias=none, lora_bias=false, no DoRA/RSLoRA, no rank or
alpha overrides, no modules_to_save or saved tensors outside decoder blocks.
Original base Q/K/V biases must remain active and untouched.

| Projection | A shape | B shape |
| --- | --- | --- |
| q_proj / o_proj |16×3584|3584×16|
| k_proj / v_proj |16×3584|512×16|
| gate_proj / up_proj |16×3584|18944×16|
| down_proj |16×18944|3584×16|

Shapes and complete A/B pairs checked directly in the safetensors header; weight
values were not materialized. module_inventory.csv enumerates every exact saved
key, expected runtime path, rank/scale, dimensions and parameter count.

## Layer and intervention definition

| Saved label | Decoder block index | Ablation location | Modules disabled |
| --- | --- | --- | --- |
| L6 |5|model.layers.5|all7 attention+MLP adapters|
| L16 |15|model.layers.15|all7 attention+MLP adapters|
| L28 |27|model.layers.27|all7 attention+MLP adapters|

For selected blocks remove the entire adapter term: base_NF4_linear(x) +
0×2×B(A(x)). Elsewhere retain2×B(A(x)). Do not zero base weights, biases,
normalizations or residuals; do not remove the block. Unselected parameters and
scales remain fixed, though their inputs can change as a consequence of ablation.
No residual direction, steering gamma, intercept or threshold is involved.

**Token scope differs from steering:** block-level parameter-contribution ablation
applies to all prompt tokens and every decode step, not just the final prompt token.
Apply before prefill, keep throughout the condition, and start a fresh KV cache for
each condition. It does not inherit the earlier token-local residual hook policy.

Saved activations use the last non-padding token. Saved layers1–27 correspond to
post-block attention+MLP residual outputs. Saved **L28 is final RMSNorm(block27
output)**, not the raw block27 output. Layer0 is the embedding input to block0.
This follows installed Qwen2 hidden-state recording and final-state replacement;
the ablation target for L28 nevertheless remains all LoRA modules in block27.
See layer_map.csv and source_excerpts.md for exact references.

All-block ablation and global adapter disabling are **structurally equivalent for
this export** because no other adapter-trained parameters were saved. Their logits
and token equivalence are not established here; that belongs to step2.

## Frozen configuration and proposed control

Preserve generation_reproduced_v1.json unchanged: pinned Qwen2.5-7B snapshot
d149729398750b98c0af14eb82c78cfe92750796, existing final adapter/tokenizer,
NF4 double quantization, FP16 base compute, SDPA; batch1, inference/eval, all
parameters frozen, GPU-only single instance, no CPU offload, cache enabled. Sampling
T0.6/top_p0.9/top_k50,150 new tokens, repetition_penalty1.1,
no_repeat_ngram_size4, plain tokenizer and original derived RNG seeds. Adapter
weights are stored FP32; the validated loader retains FP32 LoRA operations and
casts their updates to the base result dtype in PEFT's quantized forward. This is
source/config provenance, not a new measurement of loaded dtypes or placement.
The base config's BF16 default is overridden by the validated FP16 loader.
Generic configs/model.yaml defaults to unquantized/auto and is not a substitute.

Installed PEFT's4-bit forward supports a per-module disabled branch that calls
only base_layer(x). A later scoped controller can use enable_adapters(False) on
these exact modules, with an unmerged-state guard and guaranteed restoration.
Re-enabling can alter requires_grad, so restoration must preserve frozen flags as
well as active adapters/scaling. No controller is implemented or exercised here.
Do not merge/unmerge or change installed packages; reject unexpected merged state.

## Evidence and remaining boundaries

The adapter config, full adapter-file checksum, tokenizer and pinned generation
config match frozen hashes; installed library versions match the preset. Module
paths are expected from saved names/source, **not live named_modules() inspection**.
No actual packed NF4 quantization state, device placement, memory or runtime
behavior was measured here. The exact model revision used for training is not
proven by adapter_config (revision=null); the current generation revision is pinned.
These boundaries must not be described as successful step2 numerical validation.

## Outputs and reproduction

- module_inventory.csv (196 rows), tensor_inventory.csv (392), layer_map.csv (28).
- outside_block_inventory.json, adapter_tensor_header.json: exhaustive saved-key inventory.
- intervention_spec.json: declarative conditions and semantics only, not runnable ablation.
- Frozen generation, adapter/base config and plan copies; source_references.json,
  source_excerpts.md, provenance.json and validation_results.json.
- inspect_lora_ablation_setup.py: this metadata-only inspection script snapshot.

```bash
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B \
  scripts/inspect_lora_ablation_setup.py --output-dir /tmp/ablation-step1-fresh
```

Use a fresh destination. Step2 implementation/numerical checks and all later
behavioral work remain unexecuted. The reference plan stays untracked and unchanged.
