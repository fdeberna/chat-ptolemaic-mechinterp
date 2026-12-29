# Direct activation JVP feasibility pilot

## Outcome

Blocked before the first transformer layer completed. Exact operation:
`aten::_scaled_dot_product_flash_attention`, called by
`torch.nn.functional.scaled_dot_product_attention` in the first Qwen2 attention block.
PyTorch 2.4.1+cu121 reports that forward AD is not implemented for this operation.
See failure_traceback.txt. No OOM occurred and no retry or reverse-mode fallback was attempted.

The longest prompt, centered finite differences, full-model t=0 JVP, and per-layer primal/JVP
comparisons were not run after this blocker. `layer_check_status.csv` marks all 28 layers as
unavailable; it does not report invented derivative accuracy. No secants were substituted.

## Preserved numerical setup and differentiable scale

Pinned Qwen2.5-7B revision and adapter hashes match the existing NF4/FP16 series.
NF4 with double quantization, FP16 4-bit compute, FP16 unquantized base parameters,
and FP32 LoRA parameters; all parameters frozen and placed on cuda:0. Batch size 1;
evaluation mode, dropout inactive, no cache, no merge/requantization. Same adapter tokenizer,
right padding, special-token handling, final nonpadding-token pooling, and layers 1–28
(including normalized final layer 28). No attention/backend override was applied:
configuration is SDPA and its observed CUDA backend is Flash Attention.

AD method: `torch.autograd.forward_ad.dual_level` and `make_dual(t, dt=1)` under
`torch.no_grad()`. Inference mode is used only for ordinary forwards because it disables
forward AD. Dual t is passed directly into native PEFT `set_scale`; no float(t), detach,
or multiplication of both LoRA factors occurs. Intrinsic alpha/r scaling is preserved.

## Successful preliminary checks

- Short prompt: `earth_daily_motion_001_a`, 15 tokens, t=0.5.
- Ordinary pooled activations versus the existing t=0.5 store: maximum absolute difference 0.
- Actual first-block q_proj at t=0: intrinsic scale 2; forward tangent norm
  0.265869; maximum difference from the independently
  evaluated intrinsic-scaled LoRA branch 0. This verifies that the zero-scale adapter
  branch is not skipped. It is not a full-model zero-strength derivative check.
- Longest existing prompt identified, not executed: `equinoxes_001_b`,
  24 tokens. All 120 lengths: min 9,
  mean 17.39, max 24 tokens.

## Resources and timings

Peak CUDA allocator allocation across measured ordinary/JVP stages: 5.47 GiB;
peak reserved allocation: 6.09 GiB. Peak host RSS including loading:
4.61 GiB. The failed JVP was only a prefix of one layer, so its peak does not
establish memory feasibility for a complete JVP or the longest prompt. CUDA allocator
statistics exclude driver/context allocations and are not a sampled nvidia-smi peak.
Per-stage CUDA resets mean the separate model-loading GPU high-water mark was not retained.
Host ru_maxrss is a process high-water mark and includes file-backed model loading pages;
it does not isolate live tensors. Measurements are in pilot.json.

Ordinary short forward: cold 0.818 s,
warm 0.179 s. Failed JVP attempt including setup/unwinding:
0.144 s; this is NOT a completed JVP timing.
Total pilot, including one model load: 55.81 s.

For 120 prompts × 14 strengths, the warm ordinary baseline extrapolates to
301 s (5.0 min) if all prompts cost like this 15-token prompt.
Actual lengths range 9–24 tokens (mean 17.39), kernel launch overhead is important,
and loading/checkpoint/I/O time is excluded. For a compatible JVP implementation,
let measured overhead be k=completed_JVP_time/ordinary_time: compute-only time would
be approximately k × 5.0 min, with prompt-length uncertainty.
No numerical k or credible JVP runtime estimate can be inferred from this failed prefix.

## Concrete changes needed for another bounded pilot

1. Explicitly request the math SDPA backend for a subsequent pilot (keep the SDPA API,
   weights, quantization and dtypes unchanged). This changes the kernel and may change
   floating-point results, so ordinary/primal agreement must be checked again; it was
   not tried here. If preserving the exact Flash primal kernel is essential, add a
   validated custom forward-AD rule instead of switching backends.
2. An additional blocker is anticipated from source inspection, not reached in this
   run: installed bitsandbytes `MatMul4Bit` defines forward/backward but no jvp rule.
   A minimal compatible extension would add a frozen-weight JVP rule for its input:
   tangent output = linear(input tangent, the same dequantized/cast quantized weight),
   with zero bias/weight tangents. Preserve the original primal forward and quant_state;
   do not materialize a full unquantized model or enable reverse-mode parameter gradients.

Current configuration is not ready for full direct-JVP extraction. Reassess only with
a small explicitly labeled compatibility pilot after these forward-AD issues are addressed.
No full extraction or cumulative experiment was launched. Existing results are unchanged.

## Reproduce this pilot

```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/pilot_activation_jvp.py --output-root results/activation_jvp_pilot_new
```

GPU execution requires leaving the GPU-blocking sandbox. Output directories are guarded
against overwriting completed pilot metadata. All model parameters stay frozen; only pooled
ordinary activations and scalar/resource diagnostics were saved in this blocked run.
