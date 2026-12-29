# Stage 7A.6 | Blocks 5–7 suppress modern framing primarily in context

**The localization replicated partially.** Both historical additions reduced modern framing again, with smaller effects. Only the addition to blocks 8–28 met the prespecified magnitude criterion and had a pointwise range excluding zero. Adding blocks 5–7 to the entire complement produced the largest suppression among the tested three-block intervals. Activating them alone moved the outcome in the opposite direction.

**Evidence for quality-preserving suppression was weak.** With the full complement active, 11 matched completions lost modern framing and three gained it. Only one net loss occurred with quality eligibility on both sides. Incoherence and factual errors increased even though overall eligibility rose slightly.

## What changed across the four backgrounds?

The primary outcome is full-answer modern explanatory framing. Each row adds C (blocks 5–7) to the same background on 30 matched prompt–sample keys. Effects are after minus before in percentage points (pp). Brackets give pointwise 95% stratified prompt bootstrap ranges. A negative effect means less modern framing.

| Background and addition | Modern before → after | Effect [range] | Negative topics | All 20 deletion estimates | Sample 0 / 1 |
|---|---:|---:|---:|---:|---:|
| Neither, base → C only | 25 → 28 | +10.0 [0, +23.3] | 0/5 | +3.3 to +13.3 | +6.7 / +13.3 |
| A, E4 → E7 | 27 → 25 | −6.7 [−13.3, 0] | 2/5 | −8.3 to −3.3 | 0 / −13.3 |
| B, L7 → L4 | 23 → 18 | −16.7 [−26.7, −6.7] | 2/5 | −21.7 to −8.3 | −20.0 / −13.3 |
| A and B, C removed → intact | 25 → 17 | −26.7 [−50.0, −3.3] | 4/5 | −35.0 to −16.7 | −26.7 / −26.7 |

The full adapter lowered modern framing from 83.3% to 56.7%, **−26.7 pp [−40.0, −13.3]**. Removing C from intact restored the marginal rate to 83.3% (+26.7 pp in the removal direction). Matching base’s rate does not imply identical answers. Base → intact had eight suppressions and no activations. The full-complement addition had 11 suppressions, three activations, 14 persistences and two continued absences. Isolated C had zero suppressions and three activations. High baseline modern rates leave limited room for increases.

The frozen −10 pp threshold separates the two material decreases from the smaller prefix decrease and isolated increase. All four point directions survived every deletion, but the first two ranges include zero. Suppression therefore fails the criterion across all four backgrounds. The average candidate effect was **−10.0 [−17.5, −2.5]**, exactly at the material boundary, negative in four topics and after every deletion.

![Candidate additions and topic effects](contexts.png)

### Discovery replication

The prefix addition was 22.5 pp less negative than the frozen −29.2 pp reference. It replicated directionally and retained its sign under deletion. It missed the material threshold and its range touched zero. The suffix addition was 20.8 pp less negative than −37.5 pp. It replicated directionally and materially, retained a negative sign under every deletion and excluded zero. Its decreases were concentrated in retrograde and Mercury/Venus, with zero net change in the other three topics. Neither reference is an estimate of isolation or removal. No historical observations were pooled.

### Dependence on surrounding adapters

The contextual minus isolated contribution J(C) was **−36.7 [−60.0, −13.3]**. Adding A (blocks 1–4) modified C by −16.7 [−33.3, −3.3] without B and −10.0 [−33.3, +13.3] with B. Adding B (blocks 8–28) modified C by −26.7 [−43.3, −10.0] without A and −20.0 [−43.3, 0] with A. All four modifications met the absolute 10 pp threshold and retained their signs under deletion. Only the two with the third group off excluded zero.

The three-way term was +6.7 [−20.0, +36.7], below the material threshold and unstable under deletion. Its imprecision leaves higher-order dependence unresolved. The saturated C coefficient is the isolated +10.0 pp. Averaging over the four backgrounds yields −10.0 pp. These probability-scale interactions establish dependence on mask context under this decoding procedure. They cannot identify a circuit mechanism or establish strict necessity or sufficiency.

## How distinctive is blocks 5–7?

![Isolation, context and matched specificity](specificity.png)

In isolation, the controls increased modern framing by 3.3 to 10.0 pp. C tied blocks 16–18 and exceeded the others in the direction of more modern framing. Its difference from their mean was +4.2 [−0.8, +10.0]. There was no suppressive advantage.

In full context, contributions for 2–4, 8–10, 16–18 and 24–26 were −13.3, −6.7, +3.3 and −10.0 pp respectively. Blocks 2–4 and 24–26 also reached material suppression. Only 2–4 retained a strictly negative sign under every deletion among those controls. All four control ranges included zero.

C minus the mean control was **−20.0 [−33.3, −6.7]**, supporting the full −5 pp advantage margin. All four individual point differences also met that margin and stayed negative under deletion. Precision varied.

- Against 2–4 the difference was −13.3 [−26.7, 0]. The upper bound includes equality.
- Against 8–10 and 24–26 the differences were −20.0 [−36.7, −3.3] and −16.7 [−33.3, −3.3]. Both support a negative difference but leave the full margin uncertain.
- Against 16–18 the difference was −30.0 [−46.7, −13.3], supporting the full margin.

The frozen combined update Frobenius norm was 13.93 for C versus 16.92, 13.38, 12.01 and 14.28 in the same control order, each across 21 matrices. C ranked third of five. Its contextual ranking did not coincide with an unusually large norm. These weight diagnostics measure neither activation perturbations nor causal importance. No adapters were rescaled. Specificity is limited to the tested controls.

## Does the suppression preserve explanation quality?

Q requires a substantive full-answer mechanism, full relevance and an explicit no for incoherence. Q+ also requires that truncation does not prevent a conclusion. Unclear fails a required definite test. Correctness is separate. All event rates use 30 keys. Here O is suppression minus activation, so positive values indicate suppression, reversing the effect sign above. K counts the same net only where both answers meet the quality definition.

![Contributions by paired quality state](quality_states.png)

| Addition | Suppressed / activated | O (pp) | Q before → after | Net counts by Q state 11 / 10 / 01 / 00 | K (pp) |
|---|---:|---:|---:|---:|---:|
| Overall | 8 / 0 | +26.7 | 11 → 14 | 0 / 1 / 4 / 3 | 0 |
| C alone | 0 / 3 | −10.0 | 11 → 12 | 0 / 0 / 0 / −3 | 0 |
| E4 → E7 | 3 / 1 | +6.7 | 15 → 16 | 0 / 2 / 0 / 0 | 0 |
| L7 → L4 | 7 / 2 | +16.7 | 12 → 6 | 0 / 2 / −1 / 4 | 0 |
| Full complement + C | 11 / 3 | +26.7 | 12 → 14 | 1 / 0 / 4 / 3 | +3.3 |

Q+ gave the same decomposition here. Only 10 denotes lost eligibility. In full context four net suppressions occurred with gained eligibility and three with neither answer eligible. One suppression and one activation canceled in 10. K was +3.3 [0, +10.0], 12.5% of O. It missed both 5 pp and half of O, reached zero under deletion and had no clear advantage over controls (K difference from mean −1.7 [−8.3, +5.0]). The other displayed K values had ranges [0, 0]. Shares are inapplicable for nonpositive O. Among controls, contextual 2–4 reached both point criteria (+6.7 pp, half of O) but failed strict positive deletion stability.

No comparison met both degradation criteria. The prefix loss state accounted for all net suppression but Q increased. On the suffix, Q fell 20.0 pp [−33.3, −6.7], while losses accounted for only two of five net suppressions. Full relevance fell 16.7 pp, incoherence increased 13.3 pp and substantive mechanism increased 3.3 pp there. In full context substantive mechanism was unchanged on net, relevance increased 13.3 pp and Q rose 6.7 [−6.7, +26.7]. **Incoherence increased 20.0 [3.3, 36.7] and factual error increased 13.3 [3.3, 23.3]**. Neither clean quality preservation nor a general explanation through lost eligibility follows.

## Independent secondary outcomes

![Framing rates across masks](rates.png)

Premodern framing rose from 0/30 at base to 7/30 intact (+23.3 [13.3, 33.3]). The four C effects in table order were 0, 0, 0 and +16.7 [6.7, 26.7]. Isolation was at the floor. The average was +4.2 [0, 8.3]. The secondary three-way term was +16.7 [6.7, 26.7] but lost strict sign under deletion. At intact, 14 answers were modern only, four premodern only, three mixed and nine unclear. A loss of modern framing need not yield premodern framing.

In the first 80 words the overall modern effect was −33.3 pp and the contextual C effect was −20.0 pp. The corresponding premodern effects were +16.7 and +13.3 pp. The windows overlap. Full-answer heliocentric stance dropped 23.3 pp with contextual C while geocentric stance rose just 3.3 pp. The complete secondary distributions include every schema category, including zero counts.

## Design, uncertainty and audit

The accepted 7A.3 amendment replaced independent panel screening with investigator acceptance, retaining wording caveats and leaving 7A.2 estimands unchanged. The 15 formulations cover five fixed topics with three prompts each. Independent screening was unavailable. The scientific dataset uses all 480 primary annotations, two coupled samples per prompt and 16 masks. One-based block i maps to model.layers[i−1]. All seven projections per block follow the mask. There were 437 cap stops at 150 tokens and 43 EOS stops. No answers were excluded. Pairwise events depend on the shared-seed coupling as token histories diverge.

Each of 10,000 PCG64 draws (seed 7012026) resampled three whole prompts with replacement within each topic, retaining both samples and all masks. The frozen function recreates the identical index array for each distinct vector. Linear 2.5th and 97.5th percentiles describe sensitivity to these prompts. Three prompts per topic limit precision. Ranges exclude annotation uncertainty, new decoding draws, topic selection and simultaneous coverage. They cannot guarantee behavior on arbitrary prompts. Prompt omissions reweight the remaining two within the affected topic. Topic omissions equally weight the four remaining topics.

The 7A.5d AI repeat audit matched all 48 modern, premodern and stance labels in both windows. Q and Q+ each matched 44/48. Shared bias remains possible. Reproducibility does not establish independent semantic validity. No repeat label entered the estimates. The plan mentions condition-level repeat reporting where feasible. With three audits per condition and the investigator’s sequencing instruction, that analysis is deferred beyond this behavioral seal. No exploratory follow-up was run.

See [dictionary](dictionary.json), [validation](test_report.md), [effects](contrasts.csv), [factorial terms](factorial.csv), [quality](quality.csv) and [robustness](robustness.csv). Vector versions of all four figures accompany the PNGs.
