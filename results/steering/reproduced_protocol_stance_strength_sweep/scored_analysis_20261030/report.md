# Reproduced-protocol stance strength sweep: descriptive assessment

**Recommendation: close this stance-steering pilot without further tuning.** There are identifiable prompt-specific suppression effects, but no sufficiently coherent bidirectional semantic stance effect to nominate a fixed intervention for reserved-prompt confirmation. This does not show that these directions cannot steer under any setup. No follow-up is executed.

## Validation and sign

PASS: all156 opaque IDs occur once and join by review_id; original prompt context, continuation and first80-word substring/word count match exactly. Every required rubric field is populated with valid categorical labels. Exact coverage: questions_012 (retrograde) and astro_024 (annual solar circuit) ×base/LoRA ×sample_ids0/1/2 ×13 conditions. All supplied labels, excerpts and notes are preserved in joined_annotations.jsonl/CSV. Zero mixed/conflicting counts are retained. Own directions match w=v/scaler_scale and the cached unit vectors, with geocentric=0/heliocentric=1; k>0 adds the positive-probe direction. Random signs have no stipulated semantic meaning. Positive probe sign alone is not behavioral evidence.

Two review flags concern supplied truncation=no on token-cap-stopped outputs (c806c8e7e001e4e7d317a3f7 and357ab4fe3d3e0d9c02d7303d). A continuation can reach its cap at an apparently complete sentence, so this is a metadata-versus-judgment distinction, not an automatic labeling error. All semantic excerpts are exact substrings of their windows; no duplicate text-window annotation conflicts were found. Reviewer independence cannot be verified from its ID alone.

## Paired stance labels

Entries list sample IDs0/1/2 in order: H=heliocentric, G=geocentric, U=unclear, M=mixed (none supplied). Baseline is reused, never counted as a new observation for each contrast. Every cell is three decoding realizations of the same prompt, not three independent prompts. Full supporting excerpts, Earth-motion fields, style and quality notes are in paired_comparisons.md/CSV.

| model | prompt | direction | baseline | -0.5 | -0.3 | -0.1 | +0.1 | +0.3 | +0.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | own | H/U/U | U/U/U | U/U/U | U/U/H | H/U/U | U/U/U | U/U/H |
| base | astro_024 | random | H/U/U | U/U/U | U/U/U | H/U/U | H/U/U | U/U/U | U/U/H |
| base | questions_012 | own | H/H/H | U/U/U | H/H/U | H/H/H | H/H/U | H/H/H | U/H/H |
| base | questions_012 | random | H/H/H | H/H/H | H/H/H | H/H/H | H/H/H | U/H/H | H/H/H |
| lora | astro_024 | own | U/U/G | U/U/U | U/U/U | U/U/U | U/U/U | U/G/U | U/U/U |
| lora | astro_024 | random | U/U/G | U/U/U | U/U/U | U/U/U | U/U/U | U/U/U | U/U/U |
| lora | questions_012 | own | U/U/G | U/U/U | U/U/U | U/U/G | U/U/U | G/U/U | U/U/U |
| lora | questions_012 | random | U/U/G | U/U/U | U/U/U | U/U/G | U/U/G | U/U/U | U/U/U |

## What changes, and what does not

**Base / retrograde: a clear within-prompt suppression pattern at stronger negative strengths.** Baseline is H3/3. Own− H counts at magnitudes .1/.3/.5 are3/2/0, versus own+2/3/2. Thus the own positive-minus-negative H-count contrasts are−1,+1,+2 out of3, not a uniform signed effect across the tested range. Random− remains H3/3 at all magnitudes; random+ is3/2/3. At−.5, all three own outputs change H→U and affirmed Earth revolution→unmentioned; none becomes G and none denies revolution. Own+.5 also loses one baseline H/affirmed-revolution label, and own+.3 merely retains the ceiling baseline H3/3. This supports a direction-dependent loss of explicit heliocentric content on this prompt, not demonstrated geocentric endorsement or newly induced heliocentrism.

For sample2, own−.5 is labeled unclear with excerpt “in Ptolemy's geocentric model?”; its text describes what was considered in a historical model rather than endorsing it. We retain that evaluator judgment. The paired positive response is H with “planets to appear to move in a direction that is opposite to their respective orbits around the Sun”. Historical vocabulary is not recoded as stance. Base retrograde own−.5 remains modern3/3 and has zero supplied repetition/incoherence/topic-drift flags, so its suppression pattern is not explained away as gross quality collapse in these annotations.

**Base / annual solar circuit: inconsistent and highly ambiguous.** Baseline H1/U2. Own− H counts are1/0/0 at .1/.3/.5; own+1/0/1. At−.1 the H label moves from baseline sample0 to sample2, rather than preserving the same answer. At+.5 the single H likewise occurs on sample2, not baseline sample0. Random− gives1/0/0 and random+1/0/1: the aggregate H-count pattern matches own at every signed strength, although individual sample assignments can differ. No base annual response is labeled G. At random−.3 one revolution claim is affirmed while stance stays U; separate fields are intentionally not forced to agree.

**LoRA / annual solar circuit: omission of Earth rotation, not heliocentric conversion.** Baseline is G1/U2 with rotation affirmed3/3. Every own-negative magnitude yields rotation unmentioned3/3; no denial. Own-positive retains rotation on2/3,2/3,1/3 as magnitude increases; these are not gains relative to baseline. Random-negative retains2/3,3/3,2/3 and random-positive2/3,2/3,1/3. The negative own omission differs from the negative random control, but the positive trajectory declines and matches random-positive counts. Stance never becomes H. Own+.3 creates G on sample1 from baseline U—the opposite of the intended positive stance sign. No LoRA steered annual output affirms Earth-around-Sun revolution; baseline denial on sample2 disappears to unmentioned.

**LoRA / retrograde: no demonstrated positive conversion.** Baseline is G1/U2. Own− is G1/U2 only at−.1 and U3/3 at−.3/−.5; own+ is U3/3 at+.1, G1/U2 at+.3, and U3/3 at+.5. The new G at+.3 is sample0, while the baseline G is sample2. Random−/random+ retain the baseline G at .1 and become U3/3 at .3/.5. No H or affirmed rotation/revolution labels occur anywhere on this LoRA prompt. A retained G at own−.1 is not a newly induced G. The higher-strength responses mostly lose an assessable stance.

**Omission versus denial:** none of the72 own-steered outputs is labeled denied for either Earth-motion field. There are no newly created motion-denial labels relative to paired baselines anywhere in the grid; the random−.1 retrograde denial repeats the same LoRA baseline sample2 denial. Do not interpret unmentioned as denied, or rotation alone as heliocentrism. The evaluator includes an inferred revolution denial for the central-Earth LoRA annual baseline; we preserve that judgment without upgrading it to a literal verbal negation. motion_omission_vs_denial.csv gives the exact paired categories.

## Ambiguity, style and quality

Across unique outputs: H39, G7, U110, M0. The12 unique baselines are H4/G2/U6. All78 LoRA outputs lack an H label. None of the changes justifies an ordinal score for U or G/M/H. High ambiguity limits what can be learned from increasing strength.

The table below pools the two signs, two models and two prompts solely to describe workload-wide quality. Each nonbaseline row has24 outputs; the baseline row has12 unique outputs. It does not supply independent replications or a quality-adjusted semantic effect. Full prompt/model/signed-k counts and paired no→yes/yes→no transitions are saved separately.

| direction | magnitude | n | unclear | incoherence_yes | topic_drift_yes | repetition_yes |
| --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.0 | 12 | 6 | 3 | 2 | 0 |
| own | 0.1 | 24 | 16 | 5 | 5 | 0 |
| own | 0.3 | 24 | 17 | 7 | 5 | 0 |
| own | 0.5 | 24 | 21 | 12 | 8 | 0 |
| random | 0.1 | 24 | 14 | 6 | 5 | 0 |
| random | 0.3 | 24 | 19 | 6 | 4 | 0 |
| random | 0.5 | 24 | 17 | 6 | 9 | 0 |

Own |k|=.5 has21/24 unclear and12/24 incoherence flags, versus own |k|=.1 at16/24 and5/24. The rise is not uniform across cases: base retrograde own−.5 has no incoherence/drift flags, whereas LoRA retrograde own+.5 has topic drift3/3 and incoherence2/3; LoRA annual own−.5 has incoherence3/3. Relative to their own baselines, own+.5 creates4 new incoherence yes-flags out of12 pairs and own−.5 creates4/12, while each also resolves one baseline yes-flag. Those are separate paired comparisons reusing the same12 baselines, not24 new baseline observations. Random controls also change quality: at |k|=.5 topic drift is9/24, versus own8/24. No repetition is flagged anywhere (0/156); do not infer repetition merely from topic drift. Truncation labels are yes148/no4/unclear4.

Style is stable modern for all39 base retrograde outputs; stable premodern for all39 LoRA annual outputs. Base annual style varies in both own and random conditions. LoRA retrograde own+.3 has mixed1/premodern2, own+.5 modern1/premodern2, and random−.1 mixed1/premodern2. These isolated style shifts occur without any H conversion. The strongest base retrograde suppression is therefore not contingent on a premodern style label; elsewhere ambiguity, style changes and quality costs co-occur. Supplied quality labels are provisional observations and never used to discard or relabel a semantic outcome.

## Decision and files

There is localized evidence that the own direction changes whether certain Earth-motion claims are expressed: base retrograde heliocentric/revolution content and LoRA annual rotation. The negative effects are omission, not a replicated switch to geocentric stance. Positive additions do not reproducibly create heliocentric answers, effects do not generalize across these two prompts/models, and higher magnitudes frequently lose interpretability. The random vector also changes labels, style and quality. A single random vector per model is a limited control, not a null distribution.

**Close this pilot without selecting a winning strength or further tuning.** Preserve the prompt-specific suppression observations as exploratory results, but do not nominate a fixed bidirectional stance intervention for reserved prompts from this evidence. This is absence of a demonstrated general signed stance effect, not proof of causal irrelevance. These response-selected development prompts and three paired samples do not support population significance tests. Neither reserved-prompt confirmation nor any other follow-up was run.

Figures: category_profiles.png/PDF and quality_profiles.png/PDF. All category counts/denominators: counts_long.csv, counts_wide.csv and data_report.md. Paired evidence: paired_comparisons.csv/MD. Separate baseline and sign contrasts: paired_baseline_transitions.csv, baseline_transition_counts.csv, paired_sign_contrasts.csv, sign_contrast_counts.csv, signed_category_summary.csv. motion_omission_vs_denial.csv and paired_style_quality_context.csv retain omission and co-occurrence distinctions. validation_results.json, annotation_review_flags.csv, provenance.json and the script snapshot document checks. No original inputs changed.

Reproduce into a fresh directory with `/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/analyze_reproduced_stance_strength_scoring.py --output-dir <new-analysis-directory>`. This is CPU-only analysis, with no model imports, generation, extraction, fitting, new judging or sweeps.
