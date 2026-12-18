# Stage 6B | Where adapter retention changes explanatory framing

17 December 2026 · exploratory behavioral localization · [approved addendum](addendum_20261217.md) · [original plan](../stage6a_analysis_freeze_20261217/analysis_plan.md)

**Modern suppression and premodern acquisition had partly distinct profiles.** Adding blocks 5–7 produced the largest modern decline from either side. The largest premodern increases came from adding 15–18 or 23–28 to prefixes, and 5–7 to a suffix. The latter gains were sensitive to prompt composition. Changes in explanatory content and incoherence complicate a purely framing-based interpretation.

## Panel and comparisons

The primary evidence comprises all 336 frozen contextual v2.1 answers. Each of 14 conditions has the same eight prompts and three generation seeds per prompt. Linkage by review ID and generation record ID was one-to-one. Masks, 24 original prompt–seed keys per condition, sample indices, labels, derived categories, paired margins and contrast identities passed [checks](checks.json). Matched seeds allow paired comparisons even though token trajectories can diverge. Historical answers are reused evidence. The investigator accepted prior exposure to older contextual summaries before this linkage.

Each prompt has weight 1/8 and each seed within it 1/3. The estimand is the observed rate on this panel under this generation protocol. No answer was filtered. The two full-answer flags can co-occur or both be absent. B is base, I intact LoRA, E(k) retains adapters in blocks 1 through k, L(k) in k+1 through 28. The table gives positive counts out of 24. Each answer represents 4.17 percentage points (pp).

| Flag | B | I | E4 | E7 | E10 | E14 | E18 | E22 | L4 | L7 | L10 | L14 | L18 | L22 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Modern |13|6|16|9|4|9|6|8|6|15|12|10|11|11|
| Premodern |6|12|7|9|6|4|9|7|11|8|7|6|4|4|

![Full-answer curves](primary/curves.svg)

From base to intact, modern fell from 54.2% to 25.0%. Of 13 positives, 8 switched off and 5 persisted. Of 11 negatives, 1 switched on and 10 remained absent. Premodern rose from 25.0% to 50.0%. Of 6 positives, 3 switched off and 3 persisted. Of 18 negatives, 9 switched on and 9 stayed absent. Thus activation minus suppression over 24 gives −7/24 and +6/24. The identity held for every directed comparison with either reference. Both flags held in 3 base and 2 intact answers, neither in 8 each. These marginal changes do not establish one-for-one replacement.

**Closest retained sets.** We ranked absolute gaps to intact separately by side, requiring improvement over base in the intact direction. E18 and L4 matched intact modern rates, yet differed on 6 and 8 pairs respectively. E10 went below intact by two answers. Premodern L4 came within one answer, with 9 discordant pairs. E7 and E18 tied three answers short, with 9 and 13 discordant pairs. No partial configuration reached the intact premodern count. L4 retains 24 blocks, so proximity alone gives little evidence for a narrow sufficient region.

## Isolated versus contextual additions

Early and late retention effects are E−B and L−B. Adding the same sets in the complementary context gives I−L and I−E. Removing them reverses those signs. Interaction J = I−E−L+B is either contextual effect minus its isolated counterpart. Positive values put intact above the additive probability prediction. The following entries are signed counts divided by 24 to obtain probability differences.

| Outcome and quantity | 4 | 7 | 10 | 14 | 18 | 22 |
|---|---:|---:|---:|---:|---:|---:|
| Modern J |−3|−5|3|0|2|0|
| Premodern J |0|1|5|8|5|7|

For modern framing at k=7, adding the early set alone shifted the count by −4 and adding it with the suffix present by −9. The late set shifted it by +2 alone and −3 in context. The biggest late contextual decrease was −10 at k=4. Modern nonadditivity varied in sign and vanished at 14 and 22. For premodern at k=14, early alone gave −2 and late alone 0, yet adding them in context gave +6 and +8. The largest early contextual gains were +8 at both 18 and 22. The largest absolute interactions were −20.8 pp for modern at 7 and +33.3 pp for premodern at 14. Their pointwise prompt-resampling ranges were −41.7 to 0 and +4.2 to +62.5 pp. These are probability-scale departures from additivity. Bounded rates, prompt composition and sampling matter. No internal mechanism follows from the contrasts.

![Paired additions](primary/intervals.svg)

## Candidate intervals and negative findings

For consecutive a,b including endpoints 0 and 28, prefix addition is E(b)−E(a) and suffix addition L(a)−L(b). E(0)=L(28)=B and E(28)=L(0)=I. Both add blocks a+1 through b. Their difference equals J(a)−J(b) on every matched key by cancellation. This explains how changes in interaction relate the two curves without creating an independent statistic. Each series sums to I−B.

* **Modern, blocks 5–7.** E4→E7 fell 7/24 and L7→L4 fell 9/24. These represented 25.9% and 52.9% of total absolute movement respectively. Only the suffix series met the half-share concentration rule. Prefix 8–10 then fell 5/24 and 11–14 rebounded 5/24. Adding 8–10 on the suffix side instead raised the count by 3. Suffix additions 1–4 and 19–22 gave zero net change.
* **Premodern.** E14→E18 and E22→I each gained 5/24 (25% of movement each). L7→L4 gained 3/24 (30%). No top interval overlapped between sides. Adding 23–28 alone lost 2/24, despite its positive prefix-context result. Suffix 19–22 gave zero net change.
* All four series were nonmonotonic. None qualified for distributed monotonic change. That convention would require same-sign nonzero steps and no half-share concentration, without establishing smooth accumulation or excluding separated concentrations.

Ranks use absolute changes with ties retained. Unequal span widths and different surrounding adapters limit localization. At equal active counts of 10, 14 and 18, prefix minus suffix was −7, −1 and −6 modern answers and +2, −2 and +2 premodern answers. Location and active block count otherwise covary. These cumulative comparisons cannot assign independent effects to individual layers.

## Prompt composition and uncertainty

Four retrograde prompts account for half of the panel. Daily motion, annual motion, Mercury/Venus and planetary brightness each have one prompt. Intact minus base modern was negative on five prompts and zero on three. Premodern increased on four, tied on three and decreased on one. Even within retrograde, premodern changes ranged from −2/3 to +3/3. Equal weighting of the five topic means gave −31.7 and +25.0 pp versus the original −29.2 and +25.0 pp.

| Intact minus base (pp) | Omit one prompt | Omit one topic | Prompt bootstrap, central 95% |
|---|---:|---:|---:|
| Modern | −33.3 to −23.8 | −33.3 to −23.8 | −45.8 to −12.5 |
| Premodern | +14.3 to +38.1 | +19.0 to +28.6 | −8.3 to +58.3 |

Omissions reweight remaining prompts equally. We resampled eight whole prompt clusters with replacement 10,000 times (PCG64 seed 20261217), sharing draws across conditions, outcomes and all seeds. Pointwise linear percentiles describe sensitivity to empirical prompt composition. Eight purposively chosen clusters, related prompts and singleton topics make tails unstable. These ranges do not establish population coverage or capture separate decoding and annotation uncertainty.

All nominated signed effects retained direction across single omissions (for sufficiency this refers to change from base). **Rank was less stable.** A supplemental post-lock [rank comparison](robustness/interval_stability.csv) leaves nominations unchanged. Modern suffix 5–7 remained uniquely largest under every omission and equal-topic weighting. For the prefix, removing retrograde or equalizing topics favored a tie between 8–10 and 11–14 in opposite directions. Premodern prefix leaders changed to 5–7 alone without retrograde. Suffix 5–7 lost the lead without daily motion. Smaller steps including modern prefix 1–4 and premodern prefix 5–7 reached zero or reversed under omissions. No significance threshold entered selection.

## Content, relevance and quality

The first 80 words showed the same broad reference directions (modern 9→4, premodern 6→11). Modern 5–7 fell by 5 prefix and 8 suffix answers. Premodern E22→I rose by 9 in this window versus 5 overall. The windows overlap. Full-answer heliocentric stance fell 8→0, geocentric rose 1→4, with 20 intact stances unclear. Affirmed rotation fell 6→1 and revolution around the Sun 6→0. Premodern framing was more common than explicit geocentrism.

Base and intact each had 17 substantive mechanisms and 12 fully relevant answers. Paired losses were substantial despite unchanged totals. Among modern suppressions 5/8 initially substantive explanations lost that label versus 1/4 among persistences. Full relevance was lost in 5/6 versus 1/3 eligible cases. At 5–7 the corresponding mechanism losses were 4/9 versus 0/6 in prefix additions and 3/9 versus 0/6 in suffix additions. Some modern suppression thus accompanied explanatory loss, while other suppressed answers retained substance.

Among premodern activations from base to intact, 0/5 initially substantive answers lost substance, but 5/9 initially coherent-by-flag answers acquired an incoherence flag, versus 1/9 among continued absences. Overall incoherence rose 1→10, factual error 13→20, visible truncation 17→22 and truncation preventing conclusion 6→15. Repetition fell 1→0, contradiction 3→1 and topic drift 12→9. L4 had 24 factual-error flags despite its close framing rates. A substantive attempt can be incorrect. These associations cannot determine mediation.

Only six pairs were fully relevant in both base and intact. Their changes were −1/6 modern and +1/6 premodern. Requiring all four answers relevant left only 4, 3, 3, 3, 1 and 3 keys across increasing cutoffs. Such estimates can change sharply, including a zero premodern interaction at 18. Relevance itself can respond to intervention, so selection changes the panel and can conceal degradation. All primary conclusions retain every answer.

## Separate measurement sensitivity

After [locking rankings](behavior_lock.json), we used the existing balanced 48-record audit. Each entry below gives human-only / primary-AI-only positives, followed by raw and inverse-probability-weighted human minus primary AI mean differences in pp. Full-answer flags only.

| Group | Sample / eligible | Modern directions | Modern raw / weighted | Premodern directions | Premodern raw / weighted |
|---|---:|---:|---:|---:|---:|
| Base |4 / 21|2 / 0|+50.0 / +78.9|1 / 1|0 / −52.6|
| Intact |3 / 21|1 / 0|+33.3 / +28.6|0 / 0|0 / 0|
| All prefixes |20 / 141|8 / 0|+40.0 / +63.2|3 / 1|+10.0 / −4.2|
| All suffixes |21 / 141|6 / 0|+28.6 / +41.4|2 / 0|+9.5 / +5.7|

The balanced audit is not proportional to the 324 eligible answers, which exclude 12 calibration records. Raw means count each audit answer once. Weighted means divide signed inverse-probability totals by each group's realized weight sum using exact unconditional inclusion probabilities. Weighted directional totals can exceed population counts. They estimate totals under sampling variability.

All 17 modern disagreements were human-only positives. The larger prefix than suffix discrepancy is conspicuous, particularly after weighting (21.8 pp apart). Premodern raw discrepancies were similar across pooled interventions, with a sign difference after weighting. Two opposing base disagreements alone produced a large weighted imbalance. With four base and three intact answers, unequal weights and one human reviewer, neither constancy nor systematic configuration dependence is established. Pooling also hides within-group differences. The investigator's retrospective impression of human mistakes and more permissive scoring was qualitative, without independent adjudication. Neither reviewer serves as ground truth. No correction, recalibration, testing or ranking change followed.

## Record and scope

[Run index](run.json) and [data dictionary](dictionary.json) document the exports. Complete CSV files and concise summaries replace duplicate Markdown tables as approved. [Candidate content flags](primary/candidate_content.csv) link to [eligible losses](secondary/content_losses.csv) and [full matrices](secondary/content_pairs.csv). Contextual flags use intact as reference, so their transition direction reverses the signed contribution. No probe results entered the analysis. Independent confirmation would require fresh prompts and seeds with prespecified size-matched controls. Stage 6C and further experiments await investigator review.
