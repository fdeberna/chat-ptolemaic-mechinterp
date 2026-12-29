# Math-SDPA direct activation-JVP compatibility pilot

## Conclusion

Direct scalar forward-AD extraction now completes for all 28 pooled transformer layers on
both the short and longest existing prompts at t=0.5, and on the short prompt at t=0.
All saved primals and tangents are finite. JVP primals are bit-identical to ordinary
forwards under the same math SDPA backend at each checked case.

The scoped frozen-quantized-linear JVP rule passes exact primal and tangent checks.
However, full-model centered finite differences remain inconsistent at the unchanged
FP16 numerical precision. Computational feasibility is established for these cases;
full-model instantaneous derivative accuracy is NOT established by this pilot.

## Changes and preserved settings

The sole attention change is an explicit math SDPA backend, disabling Flash and memory-efficient
kernels in a scoped context. The SDPA API and model configuration remain unchanged.
Pinned Qwen2.5-7B revision/adapter/tokenizer hashes, NF4 double quantization, FP16 base
parameters/compute, FP32 LoRA tensors, final nonpadding-token pooling and layer indexing
are preserved. All parameters frozen, evaluation mode, batch size 1, no cache, no merge.

Forward AD uses a scalar dual tensor with dt=1 under torch.no_grad; ordinary forwards
use inference mode. Native PEFT set_scale receives dual t directly and preserves alpha/r=2.
No reverse graph is retained and no secants replace JVP outputs.

The anticipated bitsandbytes MatMul4Bit missing-jvp blocker was observed at the first
attention output projection after enabling math SDPA. The local context temporarily replaces
that class with a subclass that calls its original forward unchanged, retains only packed
frozen weights/state for forward AD, and applies linear(input tangent, same dequantized/cast
weight, no bias) in its JVP. The original class is restored after each scope. Dequantized
weights are temporary for the current operation; installed package files are unmodified.
Absent bias tangents are kept absent with set_materialize_grads(False).

One implementation guard initially rejected PyTorch's materialized zero bias tangent.
That failed attempt is preserved in ../activation_jvp_math_pilot. The correction was
validated before this rerun. Each attempt used one model instance sequentially; no OOM occurred.

## Custom-rule validation

All seven layer-0 projection types were tested with actual packed weights and FP16 inputs
of shape [1,15,input_width]: q/o 3584→3584; k/v 3584→512; gate/up 3584→18944;
down 18944→3584. Biased and bias-free cases were included. Primal versus unchanged
bitsandbytes, primal versus explicit dequantized fixed-weight linear, and tangent versus
explicit fixed-weight linear all had maximum absolute error 0. See quantized_linear_validation.json.
These checks validate the frozen linear rule, not every component of full-model differentiation.

## Attention-backend primal differences

Math versus original Flash pooled activations at t=0.5:
- Short prompt: layerwise relative differences 0.170%–0.501%; maximum absolute difference 0.125.
- Longest prompt: layerwise relative differences 0.417%–0.873%; maximum absolute difference 1.5.

These backend outputs are not identical. Do not silently attach math-backend derivatives
to the old Flash activation stores. Any later derivative series should use matching math-backend
primals and explicitly preserve this numerical configuration.

## Centered finite differences, short prompt at t=0.5

Relative error uses ||JVP|| as denominator. Cosines and errors are available for every
layer and step in centered_fd_checks.csv. The summary below aggregates scalar diagnostics,
not derivatives, and does not select a preferred estimate.

| Centered step | Median cosine | Minimum cosine | Median relative error | Maximum relative error |
|---:|---:|---:|---:|---:|
| 0.001 | 0.4555 | -0.0994 | 3.6896 | 14.0498 |
| 0.005 | 0.8953 | 0.3590 | 0.6186 | 3.8930 |
| 0.01 | 0.9608 | 0.4799 | 0.3053 | 1.8603 |
| 0.02 | 0.9434 | 0.5874 | 0.3326 | 1.1579 |
| 0.04 | 0.9927 | 0.5029 | 0.1208 | 1.3812 |

Smaller steps are much worse, consistent with endpoint rounding error being amplified by
1/(2h). Larger steps also have nonlinear truncation error; agreement is not monotonically
improved for all layers. At h=0.04, median agreement is strong, but some layers still have
cosine near 0.50 and relative error above 1. No step produces uniformly accurate agreement.
This supports rounding/truncation as plausible contributors but does not isolate them,
exclude a composite derivative bug, or establish instantaneous accuracy. No precision change,
extra extraction, or larger validation run was launched.

## Zero-strength behavior

The full short-prompt t=0 JVP has nonzero tangents in all 28 layers and total norm
190.0692; its primal agrees exactly with ordinary math extraction.
The isolated q_proj zero-scale test also matches its intrinsic-scaled update exactly.
Thus zero t does not bypass the trained adapter tangent in this implementation.

## Timing and resources

| Prompt | Tokens | Warm ordinary (s) | Completed JVP (s) | JVP / ordinary |
|---|---:|---:|---:|---:|
| Short | 15 | 0.1749 | 0.5858 | 3.35 |
| Longest | 24 | 0.2366 | 0.7819 | 3.30 |

Peak GPU allocation including loading: 5.60 GiB; reservation: 6.09 GiB.
Completed JVP execution peak allocation: 5.48 GiB. Peak host RSS including loading:
4.61 GiB. No OOM; post-process nvidia-smi reports 0 MiB used.
Allocator measurements exclude driver/context memory. Host ru_maxrss includes file-backed
loading pages and does not isolate live tensors. Timings are single measured passes, not
repeated benchmark distributions; cold startup was measured separately. One GPU model
instance per attempt and sequential processing; no reverse-mode graph or full unquantized
model was retained. Only pooled activations/derivatives and scalar diagnostics were saved.

For 120 prompts × 14 strengths (1,680 passes), measured short/longest JVP timings imply
16.4–21.9 minutes compute-only.
This is a planning range, not a guaranteed bound: token lengths are 9–24, mean 17.39;
shorter prompts may be faster, t=0 timing differed, and thermal variability, loading,
validation, file/checkpoint compression and I/O are excluded. Actual full extraction may
be materially slower (previous ordinary extraction had substantial checkpoint overhead).

## Recommendation and stopping scope

The math-SDPA plus validated scoped fixed-weight rule is computationally viable for the
current prompt lengths on this 8-GB GPU. It is not yet scientifically validated as an
accurate full-model instantaneous derivative pipeline. Preserve this backend label and
matching primals; resolve the finite-difference/precision validation limitation before
using derivatives in probe-sensitivity claims. No full extraction, probe decomposition,
or cumulative integration was run. Original and failed-pilot results are preserved.

## Reproduction

```bash
PYTHONPATH=/tmp/probe-sensitivity-deps:src python -B scripts/pilot_activation_jvp_math.py --output-root results/activation_jvp_math_pilot_new
```

Run outside the GPU-blocking sandbox. Existing completed output directories are guarded
against overwrite. The script and source hash are preserved alongside pilot.json.
