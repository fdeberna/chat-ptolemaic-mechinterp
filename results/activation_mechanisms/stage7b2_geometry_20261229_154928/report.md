# Stage 7B.2 | How context changes the blocks 5–7 perturbation

**Early adapters primarily reorient the candidate perturbation.** Across the 15 prompts, direction accounted for **97.7%** of the squared full-sequence interaction at block 7 and **94.7%** at the final prompt token. Every prompt showed a directional majority in both views. Late adapters then changed how the same pair of block-7 states propagated. These differences reached the next-token logits. Their relationship to modern framing remains untested.

A denotes adapters in blocks 1–4, C in 5–7 and B in 8–28. All base projections remain active. This analysis uses the fixed panel once per prompt. No additional inference was performed.

## What is established by construction

The [integrity audit](integrity_verification.json) matched all 15 prompt IDs, topics, 382 token positions and 240 passes. It verified 15 archived file digests, 3,000 tensors, 3,240 endpoint/input comparisons and 150 upstream comparisons. Independent FP64 calculations reproduced 52,212 scalar checks at the original tolerances. C changed nothing at block 4. B changed nothing at block 7. The C×B interaction there is exactly zero, so its contribution fractions are undefined.

For two perturbations u and v, the squared interaction equals the squared norm difference plus the directional term 2‖u‖‖v‖(1−cos θ). This identity partitions Euclidean distance. The empirical question is how large the terms are. All reported means below give each prompt equal weight unless labeled pooled. [Mathematical definitions](mathematical_definitions.md) · [Data dictionary](data_dictionary.md) · [Validation details](test_report.md)

## 1. From A to C at block 7

| View | Mean norms A off → on | Mean ratio | Mean angle | Mean η | Directional share | Pooled share |
|---|---:|---:|---:|---:|---:|---:|
| Full sequence | 44.48 → 46.74 | 1.053 | 32.1° | .279 | 97.7% | 97.6% |
| Last token | 5.82 → 6.41 | 1.110 | 34.2° | .301 | 94.7% | 94.5% |
| Sensitivity excluding first | 33.82 → 38.72 | 1.152 | 36.3° | .322 | 93.2% | 93.3% |

A increased the norm for 12 of 15 full sequences and 13 of 15 last tokens. The ratio averages individual ratios. The full-sequence directional fraction had median 98.7%, middle half 96.8–99.1% and range 93.1–100.0% rounded. Last-token values had median 96.3%, middle half 92.3–99.0% and range 81.6–100.0%. Magnitude changes varied more across topics than the direction-first conclusion.

| Topic, three prompts each | Full norm ratio | Full directional share | Last norm ratio | Last directional share |
|---|---:|---:|---:|---:|
| retrograde | .986 | 97.8% | 1.047 | 98.5% |
| daily | 1.115 | 96.0% | 1.138 | 94.9% |
| annual | 1.072 | 98.6% | 1.144 | 93.7% |
| Mercury/Venus | 1.003 | 99.1% | 1.104 | 91.9% |
| brightness | 1.089 | 96.7% | 1.118 | 94.8% |

[Prompt-level values](upstream_geometry.csv) · [Figure 1, magnitude and angle](figures/01_upstream.svg) · [Figure 2, squared components](figures/02_decomposition.svg)

### Position zero changes the scale

The first row contributed 99.977% and 99.967% of the squared C-off residual norm with A off and on, respectively. Its influence was smaller for the perturbation itself, at 42.4% and 31.6%, and smaller still for the squared interaction, averaging 14.7% (range 0.7–38.9%). With A off, the mean first-row reference norm was 14,065 versus 58.6 at row one.

This concentration explains why the mean full-sequence relative perturbation was only .0032 and .0040 with A off and on. Removing the first row raised these to .158 and .182. It also increased the observed amplification and angle. The directional share stayed above 80% for every prompt after exclusion. The full sequence remains primary. No other positions were excluded.

![First-position sensitivity](figures/03_position.png)

[Token rows](token_position_geometry.csv) · [First-token sensitivity](first_token_sensitivity.csv)

## 2. B changes propagation immediately and throughout the suffix

Compare C-on minus C-off at fixed A with B off versus on. The endpoints entering block 8 are identical across B. At block 8 mean full-sequence η already reached .074 for A off and .069 for A on. By block 14 these means were .246 and .304, and by block 20 they reached .363 and .428.

| Raw block 28 | Mean perturbation norms B off → on | Interaction norm | Angle | η | Mean direction | Pooled direction |
|---|---:|---:|---:|---:|---:|---:|
| Full, A off | 459.8 → 613.1 | 530.9 | 54.0° | .482 | 85.8% | 87.5% |
| Full, A on | 616.3 → 779.9 | 755.8 | 62.8° | .539 | 91.1% | 91.0% |
| Last, A off | 94.6 → 112.8 | 90.6 | 46.4° | .429 | 81.6% | 74.5% |
| Last, A on | 110.0 → 152.9 | 141.1 | 57.7° | .517 | 85.4% | 78.8% |

Direction dominated the mean at every raw boundary after 7. Individual trajectories differed. At block 28 with A on, last-token directional fractions were only 37.3% and 38.7% for s7_04_02 and s7_05_02. Their B-on perturbation norms were 3.20 and 3.68 times the B-off norms. This helps explain why energy-weighted shares are lower for that view.

**Absolute and normalized growth peak at different places.** The largest absolute increase was 27→28 for every prompt in each view and A state. The mean increases were 147.5 and 214.9 full, 22.9 and 35.1 last, in A-off/on order. No raw step decreased the mean absolute interaction. The sole individual decrease was −.049 at 12→13 for s7_05_01, last token, A off.

The largest mean η increases occurred at 7→8 for full A off (+.074) and both last-token views (+.064 and +.062). For full A on the largest was 9→10 (+.076). Neither full mean trajectory decreased. Both last-token means peaked at 27 and fell by .006 at 28, their largest decreases. Differences between successive state norms reflect accumulated computation and changing scale. They cannot isolate a block's unique contribution.

**Final RMSNorm** reduced mean absolute interactions to 245.8 and 312.4 full, 38.0 and 57.6 last. The corresponding η values were .481, .527, .427 and .507. We kept this transformation outside the residual-step rankings.

![Downstream trajectories](figures/05_downstream.png)

[Figure 4, norms](figures/04_downstream.svg) · [Figure 6, decomposition](figures/06_downstream.svg) · [Prompt trajectories](downstream_geometry.csv) · [Adjacent changes](downstream_adjacent_changes.csv) · [Extrema](residual_extrema.csv)

## 3. What the transplant controls identify

For target (a,c,b), the runner placed the **complete** block-7 state from (a,c,0) into the opposite-C carrier (a,1−c,b). Each replay received the saved state at block 8 and reproduced its natural target exactly. Only natural tensors and comparison logs were saved. Consequently the natural and replay response differences are zero for every matched endpoint. The replay analysis uses the natural copies certified by those logs.

* **Same donor pair, different B.** The same two inputs were passed through each suffix. This supports the downstream response interpretation above.
* **Different donor pairs, fixed B.** Changing A at fixed B changed the full block-28 C response with mean η .628 for B off and .609 for B on. These are comparisons of two complete input pairs. A changes the baseline as well as the C perturbation. No mismatched-A perturbation was placed on a common baseline, so a pure perturbation-swap effect is unidentified.
* **Joint dependence.** Comparing the two AC response differences across B gave mean full block-28 three-way norm 909.0 and η .586. This measures how the donor-pair difference changes across suffixes. The absolute norm uses signed vectors before reduction. Subtracting .628 and .609 would answer a different question.

Endpoint reconstruction validates the controls. It supplies no independent replication or evidence of a particular circuit. [Figure 7](figures/07_replay.svg) · [Matched geometry](transplantation_geometry.csv)

## 4. Output differences remain measurable

All 15 prompts retained nonzero centered-logit interactions in both late-context contrasts. Centering removes a vocabulary-wide additive shift.

| Centered logits | Mean angle | Mean interaction norm | Mean η | Mean direction | Pooled direction |
|---|---:|---:|---:|---:|---:|
| Change B, A off | 44.8° | 131.9 | .427 | 77.5% | 70.4% |
| Change B, A on | 57.4° | 206.6 | .515 | 85.6% | 79.6% |
| Change A, B off | 60.8° | 169.0 | .548 | 79.4% | 66.4% |
| Change A, B on | 61.6° | 218.3 | .552 | 81.7% | 72.1% |
| Change AC across B | 61.0° | 217.7 | .538 | 85.6% | 85.3% |

For each row, direction accounted for more than half on 13 of 15 prompts. Logits weight all vocabulary dimensions equally. The following quantities instead compare the probability distributions before and after C within each background.

| A | B | Mean JS, nats | Mean TV | Median TV | Top-1 changes | Mean top-10 intersection |
|---|---|---:|---:|---:|---:|---:|
| off | off | .0138 | .0920 | .0672 | 1/15 | 8.40 |
| off | on | .0148 | .0959 | .0765 | 0/15 | 8.40 |
| on | off | .0157 | .1027 | .0752 | 0/15 | 8.13 |
| on | on | .0370 | .1344 | .0867 | 1/15 | 7.80 |

The largest mean distance occurred with the full complement. Two prompts, s7_01_03 and s7_02_02, reached TV .492 and .436 there. Rank changes were uncommon despite substantial vector differences. No token meanings were assigned.

[Figure 8](figures/08_outputs.svg) · [Logits](output_geometry.csv) · [Distribution comparisons](output_distances.csv) · [Distance changes](distance_changes.csv)

## 5. Robustness and remaining questions

Removing one prompt left the mean upstream directional share at 97.5–98.0% full and 94.4–95.7% last. Removing a topic gave 97.3–98.1% and 93.8–95.5%. Even the lowest leave-one-topic-out mean directional share across the four raw block-28 cells was 77.6%. For the two centered-logit CB contrasts the corresponding minima were 73.0% and 82.7%.

The change in C-edge TV when switching B is less uniform. With A off the average was +.0039, median −.0031, and the leave-one-prompt-out mean ranged from −.0067 to +.0116. With A on the average was +.0316, median +.0094, and the range after deleting a prompt was +.0192 to +.0365. Deleting a topic gave +.0214 to +.0380 in that cell. The strength of probability redistribution therefore depends on the prompt even where vector interactions persist. [All summaries](topic_summaries.csv) · [Deletion results](robustness_summary.csv)

**Mechanistic hypothesis.** A may change which features C modifies, and B may respond differently to those changes at different operating points. Geometry alone cannot separate these possibilities or name the features. The measurements cover fixed prompts and the next-token prediction. They do not establish modern-frame suppression or quality preservation. A behavioral link would require a separately approved design with matched token histories, a prespecified framing outcome, quality controls and causal tests of whether the measured changes alter that outcome. The panel is descriptive and supplies no independent population-level confirmation.

[Provenance](provenance.json) · [Checksums](checksums.sha256)
