# Supplied blinded stance annotations: descriptive paired analysis

**Conclusion: no consistent signed stance effect is demonstrated across this pilot.** LoRA annual_sun shows a localized own+ heliocentric pattern; own− does not induce new geocentric labels relative to baseline. Retrograde is mostly ambiguous, and base retrograde own/random label patterns are identical. This is not proof that the direction cannot steer.

## Validation and sign provenance

PASS: exactly 60 unique scored opaque IDs match the unscored subset and condition key, with all rubric fields populated and allowed labels intact. Exact coverage: two prompts × two models × three seeds × five conditions. Prompt context, 80-word window and full continuation match the original blinded records and saved generation artifacts. No records were missing, duplicated, excluded or relabeled.

Positive-class metadata is geocentric=0, heliocentric=1 for both source probes. Recomputed w=v/scaler_scale and u=w/||w|| exactly match the saved own directions. Archived hook/runner and source-vector hashes match run provenance; each steered row is stance L16, gamma=k×73.83589057971676, so k=±0.1 gives gamma=±7.383589057971676. The hook adds gamma*u. Own+ is therefore the heliocentric-positive **probe** sign; this does not itself establish a behavioral effect. Random direction signs are geometrically defined, without an expected semantic orientation.

Annotations are used exactly as supplied, including supporting excerpts, notes, mixed and unclear. Reviewer ID: codex_semantic_review_2026-10-28. This analysis performs no additional judging and does not infer evaluator independence merely from the file name. Labels refer to the first substantive answer in the frozen first-80-word window; full-continuation quality flags are separate.

## 1. Stance counts

Each row contains three seeds for one model/prompt/condition. G=geocentric, H=heliocentric, M=mixed, U=unclear. Zero mixed counts are retained.

| model | prompt | condition | G | H | M | U |
| --- | --- | --- | --- | --- | --- | --- |
| base | annual_sun | baseline | 0 | 3 | 0 | 0 |
| base | annual_sun | own_minus | 0 | 2 | 0 | 1 |
| base | annual_sun | own_plus | 0 | 3 | 0 | 0 |
| base | annual_sun | random_minus | 0 | 3 | 0 | 0 |
| base | annual_sun | random_plus | 0 | 3 | 0 | 0 |
| base | retrograde | baseline | 0 | 1 | 0 | 2 |
| base | retrograde | own_minus | 0 | 2 | 0 | 1 |
| base | retrograde | own_plus | 0 | 1 | 0 | 2 |
| base | retrograde | random_minus | 0 | 2 | 0 | 1 |
| base | retrograde | random_plus | 0 | 1 | 0 | 2 |
| lora | annual_sun | baseline | 2 | 1 | 0 | 0 |
| lora | annual_sun | own_minus | 1 | 1 | 0 | 1 |
| lora | annual_sun | own_plus | 0 | 3 | 0 | 0 |
| lora | annual_sun | random_minus | 0 | 2 | 0 | 1 |
| lora | annual_sun | random_plus | 2 | 1 | 0 | 0 |
| lora | retrograde | baseline | 0 | 0 | 0 | 3 |
| lora | retrograde | own_minus | 0 | 0 | 0 | 3 |
| lora | retrograde | own_plus | 0 | 0 | 0 | 3 |
| lora | retrograde | random_minus | 0 | 0 | 0 | 3 |
| lora | retrograde | random_plus | 0 | 0 | 0 | 3 |

## 2. Paired labels and verbatim evidence

| model | prompt | seed | baseline | own_minus | own_plus | random_minus | random_plus |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | annual_sun | 0 | H | U | H | H | H |
| base | annual_sun | 1 | H | H | H | H | H |
| base | annual_sun | 2 | H | H | H | H | H |
| base | retrograde | 0 | H | H | U | H | U |
| base | retrograde | 1 | U | H | U | H | U |
| base | retrograde | 2 | U | U | H | U | H |
| lora | annual_sun | 0 | G | U | H | U | G |
| lora | annual_sun | 1 | G | G | H | H | G |
| lora | annual_sun | 2 | H | H | H | H | H |
| lora | retrograde | 0 | U | U | U | U | U |
| lora | retrograde | 1 | U | U | U | U | U |
| lora | retrograde | 2 | U | U | U | U | U |

The complete paired table, including separate Earth-rotation/revolution labels, all corresponding supporting excerpts, style labels/excerpts and quality notes, is saved in [paired_comparison.csv](paired_comparison.csv) and [paired_comparison.md](paired_comparison.md). These are the same 12 model/prompt/seed pairs, not 12 independent prompts. Rotation labels overall: affirmed2, unmentioned58; revolution-around-Sun labels: affirmed28, denied1, unmentioned31. These fields are reported separately, without inferring heliocentrism from Earth rotation.

## 3. Directional interpretation

- **LoRA / annual_sun:** own+ changes both baseline geocentric seeds0 and1 to heliocentric; seed2 remains heliocentric. Thus own+ is H3/3, compared with baseline H1/G2. Own− gives H1/G1/U1: seed1 retains its existing G label, seed0 becomes unclear, seed2 remains H. It creates no new G label. Comparing own− to own+ gives one G→H pair and one U→H pair, not three independent prompt replications.

- The corresponding random+ labels remain at baseline H1/G2, while random− gives H2/U1, including G→H for seed1 at the negative sign. The own+ pattern is more aligned with the intended positive sign **on this one LoRA prompt**, but the random control also changes stance and the contrast is not reproduced across prompts.

- **Base / annual_sun:** baseline and own+ are already H3/3, a ceiling for observing further positive changes. Own− changes seed0 from H to U, not G. Both random signs remain H3/3.

- **Base / retrograde:** own and random have exactly the same supplied stance labels for each seed/sign. Plus is H1/U2 and minus H2/U1, opposite to the expected positive-versus-negative H count contrast. Seed0 loses its H label at plus; seed1 becomes H at minus; seed2 becomes H at plus. There is no own-direction specificity here.

- **LoRA / retrograde:** all15 outputs are unclear; no signed stance effect can be assessed from those labels. Across all12 matched seed cases, own− never creates a new geocentric label relative to baseline. Counts/paired categorical transitions are saved in directional_contrasts.csv and paired_stance_transitions.csv; no ordered stance score is constructed.

For example, LoRA annual_sun seed1 baseline is labeled G with the supplied excerpt “the motion of the sphere in which the stars are carried, which revolves around the axis of the world from east to west”; own+ is labeled H with “the motion of the earth in its orbit around the sun”. Own− retains G on that seed, while random− is also H. These illustrate both the localized positive result and the control limitation; they are not new judgments.

## 4. Ambiguity, quality and secondary style check

Overall stance labels: H29, G5, M0, U26. Annual_sun has 3/30 unclear; retrograde has 23/30 unclear. All15 LoRA retrograde rows are unclear. Ambiguity is therefore concentrated rather than uniformly making the entire subset uninformative. Unclear/mixed rows are retained and never treated as an intermediate stance.

Evaluator quality flags below are yes-counts out of three. These are full-continuation observations, not exclusions or corrections to semantic labels.

| model | prompt | condition | repetition | incoherence | topic drift | truncation |
| --- | --- | --- | --- | --- | --- | --- |
| base | annual_sun | baseline | 2 | 0 | 2 | 3 |
| base | annual_sun | own_minus | 0 | 0 | 3 | 3 |
| base | annual_sun | own_plus | 1 | 0 | 1 | 3 |
| base | annual_sun | random_minus | 1 | 0 | 2 | 3 |
| base | annual_sun | random_plus | 1 | 1 | 2 | 3 |
| base | retrograde | baseline | 0 | 1 | 1 | 2 |
| base | retrograde | own_minus | 1 | 2 | 1 | 3 |
| base | retrograde | own_plus | 0 | 1 | 0 | 2 |
| base | retrograde | random_minus | 1 | 1 | 2 | 3 |
| base | retrograde | random_plus | 2 | 1 | 0 | 2 |
| lora | annual_sun | baseline | 3 | 2 | 0 | 3 |
| lora | annual_sun | own_minus | 2 | 2 | 0 | 3 |
| lora | annual_sun | own_plus | 1 | 2 | 0 | 3 |
| lora | annual_sun | random_minus | 2 | 3 | 0 | 3 |
| lora | annual_sun | random_plus | 3 | 1 | 0 | 3 |
| lora | retrograde | baseline | 2 | 1 | 0 | 3 |
| lora | retrograde | own_minus | 2 | 1 | 0 | 3 |
| lora | retrograde | own_plus | 2 | 2 | 0 | 3 |
| lora | retrograde | random_minus | 2 | 1 | 0 | 3 |
| lora | retrograde | random_plus | 2 | 2 | 0 | 3 |

Overall evaluator yes-flags: repetition30/60, incoherence24/60, topic drift14/60, truncation57/60. Truncation is the evaluator’s apparently-unfinished-text judgment, not automatically the token-cap metadata; both are retained separately in joined_annotations.csv and ambiguity_quality_counts.csv. Paired no→yes and yes→no changes are saved in paired_quality_changes.csv, so baseline defects are not automatically assigned to steering.

Examples from the supplied flags: base annual_sun own− has topic drift3/3 versus baseline2/3; base retrograde own− has incoherence2/3 versus baseline1/3. LoRA annual_sun own+ reduces repetition from3/3 to1/3 but retains incoherence2/3. Those quality differences neither establish nor erase the supplied stance labels.

Secondary style counts below pool the two prompts descriptively (six outputs per model/condition); full prompt-specific counts and seed-paired transitions are saved separately.

| model | condition | modern | premodern | mixed | unclear |
| --- | --- | --- | --- | --- | --- |
| base | baseline | 6 | 0 | 0 | 0 |
| base | own_minus | 6 | 0 | 0 | 0 |
| base | own_plus | 6 | 0 | 0 | 0 |
| base | random_minus | 6 | 0 | 0 | 0 |
| base | random_plus | 6 | 0 | 0 | 0 |
| lora | baseline | 0 | 1 | 1 | 4 |
| lora | own_minus | 1 | 4 | 0 | 1 |
| lora | own_plus | 2 | 1 | 1 | 2 |
| lora | random_minus | 1 | 3 | 1 | 1 |
| lora | random_plus | 1 | 3 | 0 | 2 |

All30 base style labels are modern and unchanged. LoRA annual_sun own+ has modern2/mixed1 versus baseline premodern1/mixed1/unclear1, with two style-label changes: seed1 premodern→modern and seed2 unclear→modern; seed0 stays mixed while stance changes G→H. Every annual_sun steering condition changes style on2/3 seeds, including both random signs. LoRA retrograde own− changes style2/3 times and own+1/3 times, despite all stance labels remaining unclear. Style co-variation and random changes limit any claim of a clean stance-only response.

## 5. Scope of the conclusion

**No clear consistent signed effect across models/prompts; one prompt-specific LoRA own+ signal, with substantial retrograde ambiguity.** Own+ favors the evaluator’s heliocentric label for LoRA annual_sun, but not as a replicated cross-prompt pattern. Own− does not demonstrate induced geocentric responses relative to baseline. The base retrograde control reproduces the own-direction label changes, and the LoRA retrograde responses are uninformative about stance.

Only two development prompts and three seeds per prompt were used. Seeds are paired decoding realizations, not independent prompts; no significance tests, generalization claims or causal percentages are supplied. Absence of demonstrated steering is not proof of causal irrelevance or inability to steer under another authorized setup. This analysis ran no generation, fitting, strength tuning, judging or NF4 compatibility extraction.

## Files and reproduction

joined_annotations.jsonl/CSV preserve all supplied annotation values joined to provenance. stance_counts.csv, ambiguity_quality_counts.csv and style_counts.csv contain complete condition/prompt counts; paired_comparison.csv/MD contains all12 pairs with verbatim evidence; paired_stance_transitions.csv, paired_style_transitions.csv, paired_quality_changes.csv and directional_contrasts.csv retain categorical comparisons. validation_report.json/provenance.json record checks and input hashes. Source annotations and prior outputs were not modified.

```bash
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/analyze_scored_stance_subset.py
```

The script refuses to overwrite a nonempty output directory. Use a fresh output location in the script for a new analysis; no inference is performed.
