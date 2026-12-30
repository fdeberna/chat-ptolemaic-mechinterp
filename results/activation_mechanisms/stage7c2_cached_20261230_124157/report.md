# Stage 7C.2 · Cached prompt transplantation

**Production is on hold.** The 22-condition implementation passed same-path cache, delivery, phase-switch and replay checks on neutral32. All 26 cached prefills matched the independent full-prefix reference exactly. After the first generated input, **0 of 104** matched-history logit comparisons passed the frozen cross-path screen. Natural controls also missed it. No threshold was changed.

The run used only the nonpanel librarian fixture. No scientific generation, historical answer reuse, semantic assessment or annotation release occurred. The [private plan](production_plan.json) specifies 660 future answers and remains unauthorized.

## Findings

1. **Prompt history was retained as designed on the fixture.** All D and R interventions delivered the exact reconstructed native FP16 tensor once, with the recipient A configuration already active as assigned and C off. Lower caches matched O through block 7. Upper caches incorporated the replacement. A separate block-8 splice reproduced all prefill K,V and logits exactly. Every old cache prefix remained intact during incremental decoding.
2. **R and K isolated lower prompt history.** In all four backgrounds they agreed exactly on blocks 1–4, the block-7 output, every upper K,V tensor in blocks 8–28 and first-token logits. In blocks 5–7 they differed at 194,186 of 196,608 key entries and 195,850 of 196,608 value entries. Both decoded with C off. This supports the history interpretation on the fixture. Panel compatibility remains untested.
3. **K and P differed by the assigned decode policy only.** They had identical native prefill computation by mask, block-7 output, complete cache, logits and first sampled ID. K disabled all 21 candidate branches before processing that ID. P kept them active. Both retained their own prefill entries. Later sampled histories can diverge as a consequence.
4. **Unchanged replacement was equivalent to O.** In every background the matched short O/U tests had identical cache and logit hashes, stopping and continuations. The unrestricted O/U pair with A=B=1 agreed through all 150 sampled IDs. The separate Stage 7A.4-style constant-mask comparator agreed on eight short natural runs and the unrestricted O comparison.
5. **The gates did not all pass.** Native casting and same-path controls passed, including eight exact natural replays, all 26 short repeats, five injected failures followed by clean replays and an unchanged factor digest. The cross-path screen remains unresolved. See [numerical validation](numerical_validation.json) and [cache comparisons](cache_semantics_validation.md).
6. **There is no semantic conclusion.** Technical equivalence on one neutral fixture does not validate answer framing or panel-level compatibility. A donor swap changes an entire prompt state and can affect subsequent history. It cannot establish full mediation, necessity, or a pure orientation mechanism unaffected by rounding. R/K isolation requires matching the boundary and upper caches on the actual prompts. All fixed-origin numerical flags must remain attached, including both flagged A comparisons on s7_05_01. No input row was removed.
7. **Estimated GPU time is 7.73 hours for 660 capped answers**, including one load. This estimate uses the instrumented path and the observed device. It excludes future panel compatibility checks, per-record factor hashing, disk commits, restarts and annotation.

## Numerical interpretation

Across all eight reconstructed fixture states, maximum relative error was 1.179%, maximum angular error 0.654°, maximum relative norm deviation 0.381% and maximum matched norm gap 0.376%. The two fixed-origin D comparisons had 2.07% and 1.74% distortion. All original state gates and native diagonal checks passed. These are fixture measurements, with no revision to historical panel flags.

At identical forced histories of lengths 33–36, the largest raw logit gap was 0.0625 and the largest probability TV was 0.00519. Raw top-1 agreed throughout, but three processed sampling supports differed by one entry. The independent reference reprocessed the whole prefix at each step. The cache path processed a single new token. The discrepancy also occurred without a replacement hook, so it cannot be attributed solely to transplantation. Different projection shapes, accumulation order and SDPA dispatch remain plausible causes. No specific kernel was isolated.

The original screen was atol=rtol=1e−5. Its failure requires investigator review before release. Same-path equality, top-1 agreement and the absence of a large observed TV shift cannot substitute for that screen. A future diagnostic could compare layerwise errors on matched natural and transplanted forced prefixes before any decision about cross-path comparability. No follow-on experiment was run.

## Resources and scope

|Unrestricted fixture arm at A=B=1|Tokens|Seconds|
|---|---:|---:|
|O|150|40.92|
|U|150|41.98|
|K|150|38.83|
|P|150|45.06|
|D1|150|43.46|

The mean was 42.05 seconds per answer on the RTX 3070 Laptop GPU. The calculation uses one 65.97-second load plus 660 times that mean. These five tests share one prompt, one seed and the most adapter-heavy A,B background. U is a timing control rather than a production arm. EOS timing, active masks and hardware load can change throughput. Peak reserved memory reached 6.09 GiB against the 7.5 GiB ceiling. The [resource record](measured_resource_budget.json) includes allocated, host and free memory plus prefill and decode timings.

## Integrity and handoff

Verified the 13-file manifest at `results/activation_mechanisms/stage7c1_design_20261230_122757/checksums.sha256`, SHA-256 `1747a7a7adb366c04b8b43882e5bf7f4acce39d73b7bb66c28c743fa195053af`. [Criteria](criteria.md) were hash-checked before model execution. [Implementation notes](implementation_notes.md), [test report](test_report.md) and [provenance](provenance.json) document the paths and checks.

The inventory has 15 prompts × two seeds × 22 unique conditions. D0 at A=0 serves both corresponding R roles. The four U rows remain technical only. All 660 answers would be new. The proposed v2.1 workload is 660 fresh primary reviews and 72 blind repeats. [Commands and restart policy](commands.md) describe the disabled launch template, immutable record order, anti-reroll safeguards and private handoff. No annotation batches exist.
