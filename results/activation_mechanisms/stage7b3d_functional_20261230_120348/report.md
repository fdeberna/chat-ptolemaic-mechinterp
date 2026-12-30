# Stage 7B.3d · Functional factorial analysis of activation transplantation

**Direction produced larger absolute centered-logit response differences than rounded magnitude on all 15 prompts. The ordering reversed on all 15 after dividing each edge by its realized input distance.** The median direction step was 9.44 times as large in the paired prompt comparison. The median direction-to-rounded-magnitude ratio was 5.28 for absolute effect and 0.497 for gain. One prompt was close to a gain tie (0.999).

The largest factor changed during propagation. Direction led at block 8. By block 14 the operating point led on every prompt. At centered logits, operating point led on 13 prompts and downstream map led on two. Both changed how the same direction contrast propagated.

**Interpretation limit.** Every rounded magnitude comparison exceeded the frozen distortion threshold. These measurements characterize the realized finite displacements. The reversal cannot identify greater intrinsic sensitivity to magnitude, and neither ranking identifies a semantic effect.

## Established inputs and analysis

The Stage 7B.3c [audit](../stage7b3c_resolution_20261230_114913/report.md) was verified before functional analysis. Its exact directory is `/home/fdebe/projects/chat-ptolemaic-mechinterp/results/activation_mechanisms/stage7b3c_resolution_20261230_114913`. Manifest SHA-256 is `c0702679eeea13698a47cfa4714e7b863aa00de1901a05f8ed099ddb0a9eb26e`.

The 180 new conditions passed the state gates. Sixty reused natural endpoints complete 240 cells. For each prompt the analysis subtracts the natural C-off output at the same operating point A and downstream map B before forming signed differences. D selects direction, M selects rounded magnitude. Every mention of M below carries that qualification. Every A comparison includes baseline-dependent casting. All response differences are computed from stored native inputs and outputs. No fitted or semantic measurements enter the analysis.

The [aggregation plan](aggregation_plan.md) was fixed before reading functional values. At fixed A,B, average the two D edges and two M edges separately. Average those four cell means within prompt, then form ratios. Gains are averaged after edge-level division by full realized input distance. Higher-order interactions use signed differences before norms. Tables below show medians across 15 equally weighted prompts unless specified. Distinct spaces have different scales. N means final RMSNorm. All residual entries in the principal tables use the full sequence.

## Descriptive results across all prompts

### Which effects were largest?

|Boundary|A|D|Rounded M|B|Largest factor by prompt|
|---|---:|---:|---:|---:|---|
|Block 8|16.78|28.30|3.26|6.91|D 15|
|Block 14|61.26|33.08|5.64|38.05|A 15|
|Raw block 28|602.89|238.37|44.24|562.16|A 14, B 1|
|N|255.49|100.80|16.88|231.18|A 13, B 2|
|Centered logits|167.78|67.22|13.28|133.37|A 13, B 2|
|Probability response L2|0.0591|0.0231|0.00684|0.0521|A 10, B 5|

These are mean conditional norms within each prompt. The norms of the signed means were smaller. In centered logits the medians of those norms were 144.07 for A, 50.81 for D, 10.37 for M and 113.92 for B. Differing directions across settings therefore matter. No residual vectors were averaged across prompts.

![Functional profiles](figures/01.png)

### How large were the steps and the gains?

Prompt medians for intended and realized lengths were 25.26 and 25.00 for D, versus 3.10 and 2.83 for M. The paired realized ratio of 9.44 is a median of prompt ratios. Each gain uses the full realized block-7 displacement, including token zero. A ratio of one means the two mean gains within that prompt match.

|Boundary|Absolute D/M|Prompts D > M|D gain|M gain|Gain D/M|Prompts D gain > M gain|
|---|---:|---:|---:|---:|---:|---:|
|Block 8|8.71|15|1.086|1.160|0.938|0|
|Block 14|7.25|15|1.459|2.002|0.700|0|
|Raw block 28|5.59|15|10.591|16.454|0.626|0|
|N|5.50|15|4.443|7.577|0.618|0|
|Centered logits|5.28|15|2.697|4.286|0.497|0|
|Probability response L2|3.63|14|0.000985|0.002464|0.397|0|

The absolute probability exception was s7_02_02 (D/M 0.788). Centered-logit D/M had mean 6.17, median 5.28, quartiles 3.07–6.52 and range 1.13–25.44. Gain D/M had mean 0.540, median 0.497, quartiles 0.413–0.605 and range 0.198–0.999. The centered-logit median edge-normalized eta was 0.215 for D and 0.045 for M. Eta uses response sizes, whereas gain uses input displacement. Different step lengths, orientations and rounding all limit a sensitivity interpretation. These gains are finite differences, with no local Jacobian estimate.

![Absolute differences](figures/02.png)

![Input-normalized gains](figures/03.png)

### Dependence on operating point and downstream map

A changes the baseline and operating point together. The intended perturbation is common at fixed D,M. Across the 60 unique matched perturbations the native perturbation gap had median 0.628% and maximum 1.322% of target length. That small discrepancy places no bound on its functional contribution. Under B, the same realized state and corresponding block-7 baseline feed both maps. B measures the change in candidate response relative to each map's own reference. Its input displacement is zero, so no B gain is defined.

|D,M origin|A centered-logit effect|B centered-logit effect|
|---|---:|---:|
|00|173.35|149.89|
|01|181.13|161.02|
|10|141.00|109.44|
|11|159.75|124.17|

These medians average over the remaining factor within prompt. Averaging over M, D=0 yielded larger A differences on 9/15 prompts and larger B differences on 10/15. The median ordering was therefore variable at prompt level.

![Operating point](figures/04.png)

![Downstream map](figures/05.png)

### Does the direction response depend on context?

Each entry gives absolute interaction norm followed by split eta. For D×A, D×B and D×M the denominator is the sum of the two D edge norms. For D×A×B it is the sum of the two D×A norms at B=0,1. Normalization occurs before averaging. A value near 0.5 means the signed change is about half the sum of the constituent norms.

|Boundary|D×A|D×B|D×M|D×A×B|
|---|---:|---:|---:|---:|
|Block 8|8.45 / .173|3.89 / .072|1.66 / .032|2.10 / .121|
|Block 14|28.42 / .411|21.02 / .296|3.23 / .048|27.28 / .437|
|Raw block 28|273.69 / .582|246.84 / .524|30.41 / .057|365.55 / .625|
|N|116.53 / .579|107.43 / .518|11.66 / .058|149.59 / .622|
|Centered logits|79.03 / .566|67.45 / .517|7.90 / .068|97.03 / .603|
|Probability response L2|.0313 / .678|.0213 / .495|.00436 / .116|.0288 / .526|

Operating point and downstream map both changed the direction response appreciably by raw block 28. D×A exceeded D×B in absolute norm on all prompts at blocks 8 and 14, 13 at block 28, 10 in centered logits and 13 in probability space. The three-way comparison shows that the operating-point dependence itself varied with the downstream map. All four interactions remained nonzero in every prompt in both output spaces. The smaller D×M interaction concerns the delivered rounded steps only. Higher-order differences have more terms and cannot be ranked as unique circuit contributions. All 11 interaction families, including A×B (median centered-logit norm 163.14), are in [factorial_interactions.csv](factorial_interactions.csv).

![Principal interactions](figures/06.png)

### Propagation and output-token sensitivity

From block 8 to raw 28, median within-prompt growth in absolute norm was 36.4× for A, 75.8× for B, 9.7× for D and 13.9× for M. Eta changed by factors of 3.52, 7.40, 0.88 and 1.38 respectively. A and B grew substantially relative to their response norms. D grew in absolute size while its relative effect declined. N reduced the norms sharply while preserving much of the normalized ordering.

Median response angles for A and B increased from 18.8° and 7.8° to 65.6° and 56.8°. D fell from 30.1° to 24.0°. M rose from 1.37° to 3.23°. At raw 28 the angular term accounted for median prompt-average squared shares of 92.4% for A, 91.8% for B, 90.7% for D and 39.2% for M. In centered logits the D and M shares were 76.0% and 36.5%. This decomposition describes the two response vectors, independently of how the input was constructed.

At raw 28, D/M absolute ratios were 5.59 full, 4.94 last and 5.68 without output token zero. Gain ratios were 0.626, 0.530 and 0.629. At block 8, excluding output zero changed the median gain ratio from 0.938 to 1.030. By raw 28 the retained norms without output zero were 99.8% for D and 98.9% for M. Every intervention included input zero. Removing an output row leaves any propagated influence of that input intact. [Propagation summaries](propagation_summary.csv) include each adjacent change.

![Output views](figures/07.png)

### Direct distribution changes and probability interactions

|Factor|JS in nats|TV|Top-1 changes / 120 edges|Top-10 overlap|
|---|---:|---:|---:|---:|
|A|.02164|.12068|21|.800|
|D|.00166|.03174|3|.925|
|Rounded M|.00009|.00892|1|.975|
|B|.02202|.13930|14|.725|

JS, TV and overlap are medians of prompt means. Top-1 counts describe dependent edges. In particular, changing A or B can change the reference distribution itself. The direct distances above compare candidate distributions. The interaction table instead differences signed baseline-relative probability vectors, preserving cancellation. Neither analysis assigns token meanings.

![Output geometry](figures/08.png)

## Consistency and robustness

|Topic · three prompts each|Centered D/M|Gain D/M|D×A norm|D×B norm|
|---|---:|---:|---:|---:|
|Retrograde|4.37|.367|33.62|29.48|
|Daily|2.17|.484|74.51|65.93|
|Annual|6.10|.497|88.47|67.45|
|Mercury/Venus|9.23|.564|115.35|105.83|
|Brightness|3.52|.589|79.03|77.57|

All topic medians share the two centered-logit orderings, with sizable differences in scale. Leaving one prompt out gave median absolute ratios 4.82–5.29 and gain ratios 0.490–0.530. Leaving one topic out gave 3.95–5.65 and 0.490–0.530. The most frequent centered-logit ranking was A > B > D > M (12 prompts), followed by B > A > D > M (two) and A > D > B > M (one). These statements describe this panel without population inference.

|Prompt|Centered D/M|Gain D/M|Prompt|Centered D/M|Gain D/M|
|---|---:|---:|---|---:|---:|
|s7_01_01|6.945|.622|s7_03_03|6.101|.999|
|s7_01_02|1.737|.367|s7_04_01|9.235|.924|
|s7_01_03|4.371|.348|s7_04_02|25.440|.382|
|s7_02_01|3.517|.484|s7_04_03|5.277|.564|
|s7_02_02|1.128|.198|s7_05_01|2.630|.671|
|s7_02_03|2.170|.564|s7_05_02|5.987|.589|
|s7_03_01|9.237|.444|s7_05_03|3.523|.448|
|s7_03_02|5.307|.497| | | |

## Numerical sensitivity and artificial states

Stage 7B.3c flagged 6/60 unique D inputs and 60/60 M inputs. Across B these give 12/120 and 120/120 flagged edges. Median distortions were 5.07% and 40.46%. Median orthogonal contamination of M was 38.05% of intended length. Token zero contributed a median 99.86% of squared distortion. Diagnostic input slicing reduced median distortion to 0.22% and 2.01%. Those values describe a slice of the numerical error only. All primary analyses retain every edge and its full-input flag.

The secondary comparison retained 108 B-specific D edges (54 unique inputs) matched to both M edges at the same A,B, yielding 216 pairings with 112 distinct B-specific M edges. Thirteen prompts contributed eight D edges each, s7_01_02 contributed four and s7_05_01 contributed none. Across the 14 available prompts, median centered D/M was 5.29 and gain D/M was 0.490. All 14 retained the opposing orderings. This checks dependence on flagged D edges only. All matched M edges remain contaminated.

Across 90 synthetic states the median distance to the nearest of four observed natural inputs was 21.48, or 48.8% of target perturbation length by median relative distance. The median recipient-relative step was 0.354% of baseline norm. These are state-level descriptors. Four anchors do not establish membership in a natural activation manifold.

![Numerical resolution and realized effects](figures/09.png)

## Hypotheses and next experiments

**A targeted token-zero control would materially improve interpretation.** The magnitude step is small, orthogonal contamination is large and the error is concentrated at that position. The existing analysis cannot say how much of the gain ordering it produced. On the same prompts, hold all later input rows fixed and compare the current delivery with a higher-precision token-zero addition maintained through the first downstream computation. Include precision-matched natural and unchanged-input controls to measure any map change. Verify actual input errors and diagonal recovery again. A separate common-token-zero arm could test dependence on that row but would also remove intended signal. A collapse of the gain reversal after improved delivery is a testable hypothesis.

**The direct bridge to stance or explanatory framing** would be a separately approved paired generation experiment using the same prompts, frozen decoding protocol and matched seeds. First vary D at fixed A,M,B and cross with B to test the observed D×B dependence. Include natural C-off and diagonal controls. Blind condition labels and randomize answer order for independent ratings under a preregistered rubric separating explicit stance from explanatory framing. Compare paired changes within prompt and retain numerical flags. Defer pure magnitude questions until delivery is better resolved. No such experiment was run and no semantic causality follows from these vector measurements.

## Integrity limits

All 66,300 source rows and signed factorial identities reproduced. The numerical audit snapshot protects against changes since that snapshot. The scientific panel originally lacked a complete checksum manifest, including a prior seal on its storage index. Recorded execution and delivery checks cannot be independently replayed from saved outputs alone. [Integrity detail](integrity_verification.json) lists the uncovered files. See [definitions](mathematical_definitions.md), [data dictionary](data_dictionary.md) and [CPU tests](test_report.md).
