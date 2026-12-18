# Bounded FP32 activation-JVP validation

**Recommendation: use the scoped FP32 arithmetic path for future instantaneous-derivative work.** The pilot supports the implementation on these prompts; FP16 tangents are not uniformly interchangeable at percent-level accuracy. No full extraction or probe analysis was run.

## Fixed model and reconstruction

One NF4 model instance was loaded for this completed attempt, with the pinned model/adapter/tokenizer and math SDPA. Packed matrices and quant-state tensors were streamed through SHA256 before and after; digests match exactly. No post-load requantization, merge, model revision change, full FP32 model, or vocabulary logits were used.
Each base matrix is decoded with its unchanged quant_state to the **same FP16-reconstructed values as the old path**, and then exactly promoted to FP32. Native FP32 linear forward AD uses the same temporary fixed matrix for the primal and tangent. This deliberately does not decode NF4 directly to different, higher-precision weight values. Only the current operation retains dequantized weights; matrices are not cached between layers.
The large embedding remains stored FP16: gather the same frozen rows and promote the selected activations to FP32. RMSNorm source computes normalization in FP32; multiplication by unchanged FP16 norm weights promotes to FP32. LoRA weights were already FP32. Small base biases are promoted locally. The old compute_dtype flag remains FP16 on the storage module but is bypassed by the explicit scoped FP32 linear computation; no conclusions rely on that flag.
Autocast disabled; CUDA matmul and cuDNN TF32 disabled; matmul precision highest. All 3631 audited activation/tangent boundaries use FP32. Audit locations include embedding output, base linear inputs/outputs, LoRA A/B, activation functions, normalization, rotary/SDPA Q/K/V/output, post-attention residual inputs, decoder residual outputs and final norm. Pooled arrays are FP32. No reverse graph is retained.
Before computation, the additional decode/cast/workspace budget was 644.5 MiB against 856.0 MiB measured free. No large unquantized tensor was promoted. All seven projection shapes passed exact FP32 fixed-weight linear primal and tangent checks, including bias-free and biased projections.
An initial harness attempt indexed a decoder tensor twice in a pooling hook. That attempt is preserved separately in ../activation_jvp_fp32_pilot, marked implementation_error; the corrected completed run is here. No OOM or OOM retry occurred.

## Primal and zero-strength checks

JVP primals match ordinary FP32 forwards bit-for-bit for short t=0.5, longest t=0.5 and short t=0. All 28 pooled primals and tangents are finite in each case. Every t=0 layer tangent is nonzero. Dual scalar t and native PEFT intrinsic scaling are preserved. See layer_finiteness_checks.csv.

## Finite-difference convergence

All diagnostic differences/norms/cosines are computed in float64. Relative error denominator is ||FP32 JVP||. centered_fd_checks.csv gives every layer, step, cosine, relative error and tangent norm (224 rows); layerwise_convergence.csv places the complete step sequence side by side per layer. The summaries below aggregate diagnostics, never derivative estimates.

| Prompt | h | Minimum layer cosine | Median relative error | Maximum layer relative error |
|---|---:|---:|---:|---:|
| longest | 0.01 | 0.9999991 | 0.043% | 0.135% |
| longest | 0.005 | 0.9999954 | 0.049% | 0.305% |
| longest | 0.001 | 0.9998477 | 0.230% | 1.745% |
| short | 0.04 | 0.9999840 | 0.458% | 0.588% |
| short | 0.02 | 0.9999990 | 0.117% | 0.146% |
| short | 0.01 | 0.9999998 | 0.034% | 0.069% |
| short | 0.005 | 0.9999977 | 0.037% | 0.214% |
| short | 0.001 | 0.9999067 | 0.165% | 1.390% |

For the short prompt, reducing h from 0.04 to 0.02 to 0.01 reduces median error approximately quadratically (0.458%, 0.117%, 0.0335%), as expected for centered-difference truncation. Smaller steps reach a rounding/cancellation floor, with worst-layer error increasing at h=0.001. The longest reduced check shows the same small-step deterioration.
At h=0.001 relative error exceeds its h=0.01 value in 28/28 short layers and 28/28 longest layers. All five short steps pass the explicit all-layer screen (cosine >0.999, relative error <2%); this is a numerical pilot screen, not a significance criterion. All reduced longest checks also pass it.
No unexplained material full-model disagreement remains at moderate steps in this pilot. The earliest-layer small-step rounding effects are localized in the per-layer tables; do not interpret h=0.001 as a superior derivative estimate simply because it is smaller. Agreement across steps and every layer, exact changed-linear checks, and exact ordinary/JVP primals collectively support implementation correctness. They do not prove correctness for all prompts/t.

## FP16 versus FP32 arithmetic

Saved compatible math-SDPA FP16 results were reused; no FP16 model was loaded or rerun. fp16_vs_fp32.csv reports every layer and both activation/tangent quantities, with FP32 norm as denominator.

| Case | Quantity | Minimum cosine | Median relative difference | Maximum relative difference |
|---|---|---:|---:|---:|
| longest_jvp.npz | derivative | 0.9991150 | 3.187% | 4.553% |
| longest_jvp.npz | pooled | 0.9999751 | 0.430% | 0.713% |
| short_jvp.npz | derivative | 0.9995594 | 0.885% | 2.969% |
| short_jvp.npz | pooled | 0.9999795 | 0.307% | 0.682% |
| short_zero_jvp.npz | derivative | 0.9998571 | 1.202% | 1.699% |
| short_zero_jvp.npz | pooled | 0.9999859 | 0.276% | 0.537% |

FP16 directions are closely aligned, but tangent magnitudes/vectors differ by several percent in some layers. This is arithmetic sensitivity of the quantized model, not a packed-weight change. A 2% relative-vector tolerance is used below only as an illustrative accuracy budget; no decomposition error budget was specified. Gains and angular projections can amplify or attenuate these errors, so this pilot does not certify downstream FP16 probe-decomposition accuracy and does not compute any probe decomposition.

- longest_jvp.npz: first layer exceeding illustrative 2% tangent difference: 3; affected layers [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25].
- short_jvp.npz: first layer exceeding illustrative 2% tangent difference: 28; affected layers [28].
- short_zero_jvp.npz: first layer exceeding illustrative 2% tangent difference: none; affected layers [].

## Resources and planning estimate

| Case | Ordinary FP32 (s) | Completed FP32 JVP (s) |
|---|---:|---:|
| Short (15 tokens) | 0.349 | 0.938 |
| Longest (24 tokens) | 0.367 | 0.929 |
| Short t=0 | 0.353 | 0.917 |

Peak GPU allocator allocation: 5.86 GiB; reservation: 6.34 GiB. Host peak RSS including loading: 4.59 GiB. Completed-attempt elapsed: 91.1 s, including loading, packed-state checks and validation.
1,680 evaluations at the measured completed JVP times imply 26.0–26.3 minutes compute-only. Use about 26 minutes as a rough planning estimate, not a benchmark bound. Timings are single passes; observed short/long differences are within timing variability. Prompt lengths span 9–24 tokens, mean 17.39; loading, checkpoint compression, I/O, validation and thermal variation can materially increase elapsed time.
Post-process nvidia-smi confirmed 0 MiB used. Allocator peaks exclude driver/context memory and do not measure other processes. Host ru_maxrss includes file-backed loading pages. FP32 is feasible for the tested batch size and maximum existing prompt length on 8 GB, with limited headroom; this says nothing about longer sequences or larger batches.

## Decision and reproduction

Use FP32 arithmetic with matching FP32 primals for subsequent derivative-sensitive work, rather than treating old FP16 derivatives/primals as identical. Retain the NF4 fixed-weight reconstruction convention and math backend. FP16 remains a possible approximation only with an explicit downstream tolerance, not validated here. Stop: no full extraction, decomposition, cumulative integration, CV, bootstrap or steering was launched.

```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/pilot_activation_jvp_fp32.py --output-root results/activation_jvp_fp32_pilot_new
```
Run outside the GPU-blocking sandbox. Source snapshot and hash are saved; existing output metadata is protected from overwrite.
