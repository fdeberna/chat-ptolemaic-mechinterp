# Stage 7A.2 | Prespecified estimation and interpretation

This document fixes the scientific definitions for the proposed panel before any inference. The release remains pending independent text review. No outcome data enter this plan. These rules replace the Stage 7A.1 conjunctive decision rule.

## Matched observations and scope

Use full_answer.modern_explanatory_frame as primary and full_answer.premodern_explanatory_frame as a separate secondary outcome. Binary flags may co-occur or both be absent. Give joint categories, stance, first-80-word results and content and quality summaries separately. Prefix and full windows overlap. Keep every saved continuation, including truncated, unclear and incoherent answers. Reject missing, duplicate or unmatched keys before analysis. Never filter by a post-intervention quality flag.

For each outcome Y, use the same 30 prompt–sample keys for all 16 masks. Let p(M) be the mean outcome under active set M. First difference the two outcomes on each key, then average both seeds, the three prompts within each topic, and the five topic means with equal weights. This equals the full-panel marginal difference. Give rates and counts out of 30 and signed contrasts multiplied by 100 in percentage points (pp). Do not treat 480 records as independent replicates. Identical seeds couple draws, but token histories can diverge. Pair-event rates depend on this coupling.

## Effects and comparisons

For T equal to C or any of 2–4, 8–10, 16–18, 24–26, use U=1–28. The before→after direction for isolation is base→T and for intact context is U∖T→intact. Define

- S(T)=p(T)−p(∅).
- N(T)=p(U)−p(U∖T).
- J(T)=N(T)−S(T)=p(U)−p(U∖T)−p(T)+p(∅).

Negative modern S or N means suppression. Negative J means a more negative contribution on the full complement. Positive premodern effects mean acquisition. Report all controls even when stronger. For each X in {S,N}, D_X(T)=X(C)−X(T) and D_X is the unweighted average over four controls. D_S(T)=p(C)−p(T) and D_N(T)=p(U∖T)−p(U∖C). Negative D favors candidate suppression. Use the same matched keys for both contrasts in a difference. Compare control and candidate selective event nets as secondary diagnostics.

## Eight-cell factorial

Let f_acb=p(a,c,b) with order A,C,B. Each bit is 1 when all adapters in that group are active. The eight rows of conditions.csv with three-bit codes provide the complete table. The bridge conditions use original group boundaries. Define d_ab=d_C(a,b)=f_a1b−f_a0b.

| Background | Signed effect |
|---|---|
| 00 | candidate_only − base = S(C) |
| 10 | E7 − E4 |
| 01 | L4 − L7 |
| 11 | intact − candidate_removed = N(C) |

Average candidate effect = (d00+d10+d01+d11)/4. Early modifications are d10−d00 at B=0 and d11−d01 at B=1. Late modifications are d01−d00 at A=0 and d11−d10 at A=1. Three-way J_ACB=d11−d10−d01+d00 equals the difference between the two early modifications and the difference between the two late modifications. J(C)=d11−d00 is the sum along either path from 00 to 11.

Use the saturated treatment-coded identity f_acb=β0+aβA+cβC+bβB+acβAC+abβAB+cbβCB+acbβACB.

| Term | Coefficient |
|---|---|
| β0 | f000 |
| βA | f100−f000 |
| βC | f010−f000 |
| βB | f001−f000 |
| βAC | f110−f100−f010+f000 |
| βAB | f101−f100−f001+f000 |
| βCB | f011−f010−f001+f000 |
| βACB | f111−f110−f101−f011+f100+f010+f001−f000 |

Main coefficients refer to all other groups off. Two-way terms refer to the third group off. The equally weighted marginal C effect is βC+(βAC+βCB)/2+βACB/4. The other marginal effects follow by permutation. J(C)=βAC+βCB+βACB. Verify all eight reconstructed cells, conditional effects, alternative paths, control cancellations and means of keywise terms versus terms of means. Use scripts/stage7_analysis.py matched() independently for each outcome, in panel order with sample 0 then 1, after a complete keyed join. Fail on identity errors above 1e−12. Effects characterize mask interventions under this fixed budget. They cannot prove logical necessity, sufficiency, mediation, individual block causality or an internal neural interaction mechanism.

## Composition and precision

Apply to effects, interactions, individual and average advantages, transition events and quality contrasts. Show all 15 prompt means, five topic means, both sample-index summaries, 15 single-prompt omissions (reweight the remaining two within that stratum) and five topic omissions (four equal remaining topics). Show deletion extrema, sign reversals and zeros, and number of negative topics. Report exact values for classification before display rounding. Treat floating cancellation within 1e−12 of a boundary as equality.

For each of 10,000 draws, sample three whole prompts with replacement independently within each of the five fixed topics. Use NumPy PCG64 seed 7012026, one array of shape (10000,5,3) with integers 0–2 in panel topic order. Retain both seeds and all 16 masks together. Use identical draws across terms and outcomes. Linear paired contrasts can be resampled as prompt-level differences. Report pointwise 2.5th and 97.5th percentiles by linear interpolation. A bound equal to zero includes zero. These ranges describe sensitivity to prompt composition with three prompts per topic. They exclude annotation uncertainty, independent decoding resampling, topic selection and simultaneous coverage. No significance gates or post hoc selection.

## Graded evidence

The investigator-selected margins are prospective practical choices. Never combine these dimensions into a single pass or fail.

1. **Magnitude.** Report all four modern d values, their mean and control effects. An effect ≤−10 pp is materially suppressive. Label smaller decreases, zeros and increases separately. Show marginal reference rates and any floor or ceiling.
2. **Robustness.** Call material suppression composition-robust when all 20 deletion estimates stay strictly negative. Separately show negative-topic count, seed results and deletion values. For either sign of a modification report retention of its strict direction under every deletion.
3. **Precision.** State whether each pointwise range excludes or includes zero. Imprecision leaves the size unresolved. Report it alongside materiality.
4. **Replication.** Compare d10 with historical −29.2 pp and d01 with −37.5 pp separately, including differences in magnitude. Negative = directional replication, ≤−10 pp = material replication. Grade robustness and precision separately. Historical data are descriptive references only. No pooling.
5. **Context.** Context-general suppression across tested backgrounds requires all four d values ≤−10 pp. Describe heterogeneity even then. Give signed J, conditional modifications and J_ACB. Absolute modification ≥10 pp is material. Report precision and sign stability independently. A small or imprecise estimate cannot establish invariance.
6. **Specificity.** Grade S and N separately. D_X≤−5 pp denotes material average advantage. Every D_X(T) must be ≤−5 pp for material advantage over every tested control. Report smaller point advantages and each comparison's deletion sensitivity. Upper bound below zero supports a negative difference, upper bound ≤−5 pp supports the full margin. Make the corresponding distinction for each individual control. Show comparable and stronger controls directly. No claim of uniqueness across other intervals.

## Selectivity, degradation and quality

Use v2.1 labels exactly. Define Q by full-answer mechanism=substantive AND answers_question=yes AND quality.incoherence=no. Define Q+ as Q AND truncation_prevents_conclusion=no. Unclear does not satisfy a required definite label. Preserve unclear counts. Correctness is separate from mechanism and relevance.

For each ordered contribution above, before and after modern flags are m0,m1. Ordinary suppression R=m0(1−m1), activation H=(1−m0)m1. Ordinary net suppression O=mean(R−H) is the negative of the modern contribution. For q0,q1 use Q and repeat with Q+. Selective suppression and activation are Rq0q1 and Hq0q1. K=mean[(R−H)q0q1] is net selective suppression. Report counts and rates of both gross events, nets and all four quality transitions 11,10,01,00 over **all 30 keys**. Each transition contribution multiplies the event by the transition indicator. Verify sums for each gross event and net and verify 11 equals the selective component. Only 10 records a loss of the composite. Show 01 and 00 explicitly.

Grade K≥5 pp, K≥O/2 when O>0, Q+ sensitivity, strict positive sign under deletions and pointwise precision separately. For nonpositive O report the share as inapplicable. Flag a degradation-compatible pattern when Q falls by ≥10 pp and net suppression in 10 accounts for at least half of positive O. Give both components separately. This pattern cannot establish a cause of the change. Report gains, losses, marginal rates and full transitions for substance, full relevance, repetition, incoherence, drift, internal contradiction, factual error, visible truncation and truncation preventing conclusion. Include cap hits, EOS, lengths and cross-tabs with modern persistence, absence, activation and suppression. Preserve primary labels after independent repeat review. Report repeat agreement and signed discrepancies for both frames and Q, by condition where feasible, with denominators. Three per condition is sparse. The audit is descriptive and supplies no automatic corrections.
