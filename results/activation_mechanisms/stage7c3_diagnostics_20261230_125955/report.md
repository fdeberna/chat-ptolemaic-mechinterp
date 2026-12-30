# Stage 7C.3 · Why cached and full-prefix decoding differ

**The first discrepancy is a native computation effect in block 1, before any transplant or candidate phase switch.** It occurs with every adapter off. Changing only the number of rows presented to the same quantized query projection reproduced both live outputs exactly. A separate attention probe found a smaller shape-dependent difference with fixed Q,K,V. The fixture provides no affirmative evidence of a cache or intervention implementation defect. It cannot establish that those two mechanisms explain every downstream discrepancy.

**Production remains on hold.** All 26 prefill logits matched exactly. All 104 incremental comparisons again failed the original raw-logit screen (atol and rtol both 1e−5), including all 32 natural O/P comparisons. No failed test has been reclassified. No amendment was applied.

## What was compared

One neutral32 fixture, four A,B backgrounds and four forced suffix IDs. Every comparison used an identical history, without sampling. O keeps C off, P keeps C on, K turns C off after native prefill, R supplies the natural C-on residual with C off, D0 and D1 swap donor direction at fixed magnitude origin zero, and U clones the unchanged live tensor. There are 22 distinct condition rows plus four U checks. The two A=0 R conditions share D0. The study covers four incremental positions, not independent prompts or a full generation.

## Earliest differences and computational causes

1. **Projection shape was sufficient.** The last embedding, input RMSNorm output and actual query projection input matched exactly in all 104 incremental comparisons. The block-1 base query projection differed in all 104. Its relative L2 error ranged from 0.0132% to 0.0305%. All 196 NF4 base projections called bitsandbytes GEMV on each incremental pass. Full prefixes used 196 weight dequantization calls with the linear path. The corresponding first input shapes were [1,1,3584] and [1,L,3584] with L=33…36.
2. **A direct control reproduced the split.** In O_00, the same normalized row was evaluated alone and repeated L times with exactly the same block-1 query weights. The single-row result matched the cached output and the final repeated row matched the full-prefix output at all four lengths. Between 1,202 and 1,307 of 3,584 coordinates differed. Maximum absolute gaps were 0.0078125 or 0.03125. This locates a real shape-dependent difference without LoRA, cache mutation or a changed input vector.
3. **Attention also contributed an independent source of variation.** Both profiled block-1 calls at length 33 used the PyTorch FlashAttention operator family. With the full path's K,V and final Q held fixed, evaluating the single last query with all keys visible versus taking the last row of causal attention changed 349 coordinates, maximum 0.0004883 and relative L2 0.00974%. This probe changes query shape and causal dispatch together. It does not isolate a specific CUDA reduction or imply a backend switch.
4. **Positions and masks were consistent.** Unpadded sequences used positions 0…L−1 or the single position L−1, with matching cache positions. The internal SDPA mask was absent and its causal flag selected the appropriate last-row visibility. Existing K,V entries stayed exactly intact on every append. Earlier prompt rows can nevertheless change when *recomputed* in a longer matrix. In O_10, 57,007 prompt coordinates differed at block 7 at length 33, with relative L2 0.00145%. U exactly reproduced O on each respective path. D and R forced those 32 prompt rows back to the exact assigned block-7 tensor.
5. **Later stages receive different inputs.** Qwen RMSNorm computes the variance in FP32 and casts back. Median final normalized last-row discrepancy was 0.123% across the 104 checks. Both LM heads received [1,1,3584]. A different head input shape does not explain the onset. Fused rounding, accumulation order, dequantization details and FP32 LoRA matrix shapes remain plausible contributors. No individual arithmetic instruction was isolated and no precision or hardware sweep was performed.

See [operation measurements](operations.csv), [dispatch trace](dispatch.json), [fixed-input probes](checks.json) and [source inspection](methods.md).

## Propagation and phase history

![Layerwise matched numerical errors](layerwise_propagation.png)

Across the 88 unique incremental comparisons excluding U, the median last-token residual error was 0.0726% at block 1, 0.1203% at block 7, 0.1223% at block 8, 0.1637% at block 14 and 0.1405% at block 28. At block 28 the corresponding median new-key and new-value errors were 0.0044% and 0.2031%. Full-history relative norms can hide larger last-row discrepancies because they include all prompt energy. The [layer table](layerwise_error_propagation.csv) separates full, prompt, last-row, newly computed K,V and complete K,V discrepancies.

**D and R.** In every matched comparison the last-row residual and new K,V error metrics agreed with O through block 7. At block 8 the new key and value error metrics still agreed, but the outgoing residual error changed. That is where attention can first read the changed downstream prompt history. The error did not start there.

**K.** Its last-row error metrics agreed with O through block 4 and differed starting at block 5. Block-5 new K,V error metrics still matched O, then differed at block 6. This is consistent with reading the native C-on prompt cache under a C-off decode mask. The independent reference zeroed each C adapter contribution only on suffix positions. It did not use a constant-mask approximation.

**Exact controls.** K and P had identical prefill K,V and logits. R and K differed in prompt K,V only in blocks 5–7, with exact block-7 delivery and first logits. D/R and O had identical lower seven prompt caches. O/U matched on both paths, including incremental cache tensors. The prior 7C.2 phase-switch and sampled checks remain historical evidence. No sampled trajectory was rerun here.

## How large were the discrepancies?

Each row gives medians over 16 matched incremental comparisons. All entries except the last column are percentages. TV is total variation. R includes its two D0 aliases. The final column counts raw relative L2 errors strictly above both matched natural controls.

|Arm|Raw logit relative L2|Centered relative L2|Raw TV|Processed TV|Above both / 16|
|---|---:|---:|---:|---:|---:|
|O|0.1400|0.1381|0.0234|0.0726|—|
|P|0.1709|0.1457|0.0300|0.0663|—|
|D0|0.1307|0.1235|0.0235|0.2793|1|
|D1|0.1665|0.1385|0.0193|0.1206|8|
|R|0.1517|0.1351|0.0362|0.0968|4|
|K|0.1339|0.1345|0.0234|0.0460|3|

![Natural and intervention distributions](matched_discrepancies.png)

**Excesses were real but metric-dependent.** D1 had the largest individual raw relative L2 discrepancy, 0.626% at D1_11 on the first forced input, versus a natural maximum of 0.555%. Its median paired difference from O was +0.0113 percentage points for raw relative L2 and −0.0083 points after centering. D0 had the largest median processed TV but exceeded both controls in only 6/16 matched cases. R exceeded both controls on raw TV in 9/16. K showed no consistent excess. Its median paired raw relative L2 differences versus O and P were −0.0178 and −0.0184 points. These comparisons do not prove correctness by similarity. The region-specific identities, actual cache checks and controlled operation probes provide separate evidence.

![Paired control comparisons](paired_controls.png)

**Sampling can amplify small score differences.** Raw and processed top-1 agreed on all 104 checks. Exact raw top-5, top-10 and top-50 set agreement was 103/104, 101/104 and 91/104. The largest raw TV was 0.005187 and maximum raw Jensen–Shannon divergence was approximately 0.000015 nats. After the frozen sampling processors, maximum TV reached 0.022744 and maximum JS reached 0.007963 nats. At O_11 step 3, raw TV of 0.000240 became processed TV of 0.022744. Support membership changed by one entry there, in its U duplicate and at D0_11 step 1. These are three recorded rows and two distinct events. A stable argmax does not ensure identical sampling. No semantic conclusion follows.

[Matched controls](intervention_cross_path_comparison.csv) · [Natural baseline](natural_cross_path_baseline.csv) · [Distribution metrics](sampling_distribution_comparison.csv) · [Paired summaries](matched_summary.csv)

## Recommendation and resources

The original elementwise tolerance is useful as a strict discrepancy detector. It is poorly suited as the sole acceptance criterion for native NF4/FP16 paths with different matrix shapes. Keep it recorded. Preserve exact same-path, delivery and cache gates. The [prospective proposal](proposed_validation_policy.md) describes independent calibration, decision-based limits and a separate held-out validation set. No bound can be justified from this single fixture. Investigator approval is required before any policy change or further execution.

The complete run on the RTX 3070 Laptop GPU took **149.66 seconds** synchronized wall time, including 44.14 seconds loading and 105.52 seconds for the instrumented work and checks. Peak reserved memory was **6.09 GiB** versus the 7.5 GiB limit. Peak allocated memory was 5.60 GiB. These are completed-run figures, excluding two preliminary instrumentation attempts without complete timing or peak records. The [development log](development_log.md) records both corrections. Their partial data were excluded. Adapter factors retained their original digest. No production or scientific answers were generated, and no annotation or historical answer reuse occurred.
