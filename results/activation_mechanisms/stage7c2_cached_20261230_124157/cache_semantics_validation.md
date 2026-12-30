# Cache validation on neutral32

## What was directly checked

The same forced four-token suffix was used in all 26 rows. Cache length was 32 after prefill, then 33 through 36. Position IDs for each of 28 layers and cache positions were 0…31 followed by 32…35. The causal LM received an unpadded all-ones mask growing by one. The post-hook saw the same cache object as the model input. For each K and V, shape was [1,4,L,128], FP16 and finite. Each step retained every previous position exactly. Prefix integrity was checked on the actual tensors before reducing to hashes.

The seventh layer updates K,V before returning its residual. A one-shot post-hook changes the tensor seen at layer 8. The lower seven cache entries already exist. Entries 8–28 are then built under the recipient B mask. Each synthetic or natural replacement used the declared A before replacement and C off on all steps. Each had identical lower seven caches to O in its own background and changed upper cache values. A separate cached pass spliced at block-8 entry and exactly reproduced all 56 cache components and logits on every prefill. No prompt patch executed on newly generated positions.

## Controlled comparisons

All comparisons below cover all four A,B backgrounds. R includes its two D0 aliases. cache_comparisons.csv records mismatches, maximum absolute error and L2 error for each individual prompt K and V tensor.

|R versus K block range|Unequal key entries|Unequal value entries|Maximum absolute K / V gap|
|---|---:|---:|---:|
|1–4|0|0|0 / 0|
|5–7|194,186 of 196,608|195,850 of 196,608|0.875 / 0.884521|
|8–28|0|0|0 / 0|

R and K had the same post-block-7 tensor, first-token logits and downstream prompt K,V. Every candidate layer differed in keys and values. Both used C off during decoding. Under these verified conditions K−R compares lower prompt histories. It does not identify the contribution of a particular layer, head or key versus value. Full raw logits changed on each of the four subsequent fixed inputs in every background. This observation concerns tensor equality only.

K and P matched at every prefill layer and in first-token logits. The K controller disabled all 21 candidate projections before the first generated ID entered the model. P kept them active. All later fixed-history logits differed, with no A or B mask change. The changed decode policy is the only assigned difference. After free sampling, later histories can themselves differ.

O and U had identical prompt and incremental caches and logits and identical short sampled IDs in every background. The unrestricted matched O/U pair at A=B=1 also agreed through the entire 150-token cap. U returned a fresh clone of the live unpatched tensor. No other intervention used that identity shortcut.

## Independent numerical path

The no-cache reference recomputed the complete prefix after each fixed input, applying D or R only to the original 32 rows. Its K arm used the actual C-on prompt computation and per-position zeroing of the C LoRA contribution on subsequent rows. It never approximated K by leaving C on for all rows. All 26 initial logits matched exactly. At lengths 33–36 all 104 last-logit comparisons missed the frozen atol=rtol=1e−5 screen.

|Arm|Decode comparisons|Median relative L2 logit discrepancy|Maximum absolute gap|Maximum raw probability TV|
|---|---:|---:|---:|---:|
|D0 and D1|32|0.001416|0.062500|0.003837|
|R excluding aliases|8|0.001647|0.031250|0.002447|
|K|16|0.001339|0.037109|0.003392|
|O|16|0.001400|0.039063|0.005187|
|U|16|0.001400|0.039063|0.005187|
|P|16|0.001709|0.035156|0.003379|

Raw top-1 agreed throughout. Top-ten common membership was at least nine. Three decode comparisons changed processed sampling support by one entry. Rank agreement does not waive the logit screen. Natural O and P misses show that replacement is unnecessary for discrepancies to appear. Query length, SDPA dispatch, quantized projections and FP16 reductions may all differ. These measurements cannot assign a cause or prove interchangeability. The failed cross-path screen remains a release hold.
