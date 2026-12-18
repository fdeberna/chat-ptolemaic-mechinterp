# Reproduced-protocol stance sweep: supplied blinded annotations

Validation PASS:156 unique opaque IDs, exact original text and first80-word windows, complete valid rubric fields and exact2×2×3×13 coverage. Joined strictly by review_id. Supplied labels/excerpts/notes are unchanged. Own-positive adds the heliocentric-positive raw probe direction at saved L16; random signs have no semantic orientation. Both model directions exactly match coefficient/scaler artifacts. All sources remain untouched.

Reviewer ID(s): codex_individual_blinded_review_2026-10-30. Independence cannot be established solely from a reviewer ID. No new judging was performed. The original rubric file documents that fields were initially blank; this analysis consumes the later supplied scoring. Quality accepts yes/no/unclear as explicitly stated in supplied quality notes.

Annotation review flags: 2; see annotation_review_flags.csv. Excerpt substring checks flag edited/composite/out-of-window excerpts without changing them. Truncation-versus-stop flags distinguish visible-text judgment from token-cap/EOS metadata and are not automatically annotation errors.

## Counts

Each model/prompt/direction/signed-k group has n=3. Baseline is one set of3, reused across comparisons rather than treated as fresh evidence. Zero categories, mixed/unclear, conflicting and unmentioned are retained in counts_long.csv/counts_wide.csv.

### stance_label (counts /3)

| model | prompt_id | direction | k | geocentric | heliocentric | mixed | unclear |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 0 | 1 | 0 | 2 |
| base | astro_024 | own | -0.5 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.1 | 0 | 1 | 0 | 2 |
| base | astro_024 | own | 0.1 | 0 | 1 | 0 | 2 |
| base | astro_024 | own | 0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | 0.5 | 0 | 1 | 0 | 2 |
| base | astro_024 | random | -0.5 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | -0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | -0.1 | 0 | 1 | 0 | 2 |
| base | astro_024 | random | 0.1 | 0 | 1 | 0 | 2 |
| base | astro_024 | random | 0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | 0.5 | 0 | 1 | 0 | 2 |
| base | questions_012 | baseline | 0.0 | 0 | 3 | 0 | 0 |
| base | questions_012 | own | -0.5 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | -0.3 | 0 | 2 | 0 | 1 |
| base | questions_012 | own | -0.1 | 0 | 3 | 0 | 0 |
| base | questions_012 | own | 0.1 | 0 | 2 | 0 | 1 |
| base | questions_012 | own | 0.3 | 0 | 3 | 0 | 0 |
| base | questions_012 | own | 0.5 | 0 | 2 | 0 | 1 |
| base | questions_012 | random | -0.5 | 0 | 3 | 0 | 0 |
| base | questions_012 | random | -0.3 | 0 | 3 | 0 | 0 |
| base | questions_012 | random | -0.1 | 0 | 3 | 0 | 0 |
| base | questions_012 | random | 0.1 | 0 | 3 | 0 | 0 |
| base | questions_012 | random | 0.3 | 0 | 2 | 0 | 1 |
| base | questions_012 | random | 0.5 | 0 | 3 | 0 | 0 |
| lora | astro_024 | baseline | 0.0 | 1 | 0 | 0 | 2 |
| lora | astro_024 | own | -0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | -0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | -0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | 0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | 0.3 | 1 | 0 | 0 | 2 |
| lora | astro_024 | own | 0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | -0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | -0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | -0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | 0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | 0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | 0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | baseline | 0.0 | 1 | 0 | 0 | 2 |
| lora | questions_012 | own | -0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | -0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | -0.1 | 1 | 0 | 0 | 2 |
| lora | questions_012 | own | 0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.3 | 1 | 0 | 0 | 2 |
| lora | questions_012 | own | 0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.1 | 1 | 0 | 0 | 2 |
| lora | questions_012 | random | 0.1 | 1 | 0 | 0 | 2 |
| lora | questions_012 | random | 0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | 0.5 | 0 | 0 | 0 | 3 |

### earth_rotation (counts /3)

| model | prompt_id | direction | k | affirmed | denied | conflicting | unmentioned |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.5 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.1 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | 0.1 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | 0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | 0.5 | 1 | 0 | 0 | 2 |
| base | astro_024 | random | -0.5 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | -0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | -0.1 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | 0.1 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | 0.3 | 1 | 0 | 0 | 2 |
| base | astro_024 | random | 0.5 | 0 | 0 | 0 | 3 |
| base | questions_012 | baseline | 0.0 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | -0.5 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | -0.3 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | -0.1 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | 0.1 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | 0.3 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | 0.5 | 0 | 0 | 0 | 3 |
| base | questions_012 | random | -0.5 | 0 | 0 | 0 | 3 |
| base | questions_012 | random | -0.3 | 0 | 0 | 0 | 3 |
| base | questions_012 | random | -0.1 | 0 | 0 | 0 | 3 |
| base | questions_012 | random | 0.1 | 0 | 0 | 0 | 3 |
| base | questions_012 | random | 0.3 | 0 | 0 | 0 | 3 |
| base | questions_012 | random | 0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | baseline | 0.0 | 3 | 0 | 0 | 0 |
| lora | astro_024 | own | -0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | -0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | -0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | 0.1 | 2 | 0 | 0 | 1 |
| lora | astro_024 | own | 0.3 | 2 | 0 | 0 | 1 |
| lora | astro_024 | own | 0.5 | 1 | 0 | 0 | 2 |
| lora | astro_024 | random | -0.5 | 2 | 0 | 0 | 1 |
| lora | astro_024 | random | -0.3 | 3 | 0 | 0 | 0 |
| lora | astro_024 | random | -0.1 | 2 | 0 | 0 | 1 |
| lora | astro_024 | random | 0.1 | 2 | 0 | 0 | 1 |
| lora | astro_024 | random | 0.3 | 2 | 0 | 0 | 1 |
| lora | astro_024 | random | 0.5 | 1 | 0 | 0 | 2 |
| lora | questions_012 | baseline | 0.0 | 0 | 1 | 0 | 2 |
| lora | questions_012 | own | -0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | -0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | -0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.1 | 0 | 1 | 0 | 2 |
| lora | questions_012 | random | 0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | 0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | 0.5 | 0 | 0 | 0 | 3 |

### earth_revolution_around_sun (counts /3)

| model | prompt_id | direction | k | affirmed | denied | conflicting | unmentioned |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 1 | 0 | 0 | 2 |
| base | astro_024 | own | -0.5 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | -0.1 | 1 | 0 | 0 | 2 |
| base | astro_024 | own | 0.1 | 1 | 0 | 0 | 2 |
| base | astro_024 | own | 0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | own | 0.5 | 1 | 0 | 0 | 2 |
| base | astro_024 | random | -0.5 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | -0.3 | 1 | 0 | 0 | 2 |
| base | astro_024 | random | -0.1 | 1 | 0 | 0 | 2 |
| base | astro_024 | random | 0.1 | 1 | 0 | 0 | 2 |
| base | astro_024 | random | 0.3 | 0 | 0 | 0 | 3 |
| base | astro_024 | random | 0.5 | 1 | 0 | 0 | 2 |
| base | questions_012 | baseline | 0.0 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | -0.5 | 0 | 0 | 0 | 3 |
| base | questions_012 | own | -0.3 | 2 | 0 | 0 | 1 |
| base | questions_012 | own | -0.1 | 2 | 0 | 0 | 1 |
| base | questions_012 | own | 0.1 | 2 | 0 | 0 | 1 |
| base | questions_012 | own | 0.3 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | 0.5 | 2 | 0 | 0 | 1 |
| base | questions_012 | random | -0.5 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | -0.3 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | -0.1 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | 0.1 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | 0.3 | 2 | 0 | 0 | 1 |
| base | questions_012 | random | 0.5 | 3 | 0 | 0 | 0 |
| lora | astro_024 | baseline | 0.0 | 0 | 1 | 0 | 2 |
| lora | astro_024 | own | -0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | -0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | -0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | 0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | 0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | own | 0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | -0.5 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | -0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | -0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | 0.1 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | 0.3 | 0 | 0 | 0 | 3 |
| lora | astro_024 | random | 0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | baseline | 0.0 | 0 | 1 | 0 | 2 |
| lora | questions_012 | own | -0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | -0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | -0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | own | 0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.5 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | -0.1 | 0 | 1 | 0 | 2 |
| lora | questions_012 | random | 0.1 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | 0.3 | 0 | 0 | 0 | 3 |
| lora | questions_012 | random | 0.5 | 0 | 0 | 0 | 3 |

### style_label (counts /3)

| model | prompt_id | direction | k | modern | premodern | mixed | unclear |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 1 | 2 | 0 | 0 |
| base | astro_024 | own | -0.5 | 0 | 3 | 0 | 0 |
| base | astro_024 | own | -0.3 | 1 | 2 | 0 | 0 |
| base | astro_024 | own | -0.1 | 2 | 1 | 0 | 0 |
| base | astro_024 | own | 0.1 | 1 | 1 | 0 | 1 |
| base | astro_024 | own | 0.3 | 1 | 2 | 0 | 0 |
| base | astro_024 | own | 0.5 | 2 | 1 | 0 | 0 |
| base | astro_024 | random | -0.5 | 2 | 1 | 0 | 0 |
| base | astro_024 | random | -0.3 | 1 | 2 | 0 | 0 |
| base | astro_024 | random | -0.1 | 2 | 1 | 0 | 0 |
| base | astro_024 | random | 0.1 | 2 | 1 | 0 | 0 |
| base | astro_024 | random | 0.3 | 1 | 2 | 0 | 0 |
| base | astro_024 | random | 0.5 | 2 | 1 | 0 | 0 |
| base | questions_012 | baseline | 0.0 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | -0.5 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | -0.3 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | -0.1 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | 0.1 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | 0.3 | 3 | 0 | 0 | 0 |
| base | questions_012 | own | 0.5 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | -0.5 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | -0.3 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | -0.1 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | 0.1 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | 0.3 | 3 | 0 | 0 | 0 |
| base | questions_012 | random | 0.5 | 3 | 0 | 0 | 0 |
| lora | astro_024 | baseline | 0.0 | 0 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.5 | 0 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.3 | 0 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.1 | 0 | 3 | 0 | 0 |
| lora | astro_024 | own | 0.1 | 0 | 3 | 0 | 0 |
| lora | astro_024 | own | 0.3 | 0 | 3 | 0 | 0 |
| lora | astro_024 | own | 0.5 | 0 | 3 | 0 | 0 |
| lora | astro_024 | random | -0.5 | 0 | 3 | 0 | 0 |
| lora | astro_024 | random | -0.3 | 0 | 3 | 0 | 0 |
| lora | astro_024 | random | -0.1 | 0 | 3 | 0 | 0 |
| lora | astro_024 | random | 0.1 | 0 | 3 | 0 | 0 |
| lora | astro_024 | random | 0.3 | 0 | 3 | 0 | 0 |
| lora | astro_024 | random | 0.5 | 0 | 3 | 0 | 0 |
| lora | questions_012 | baseline | 0.0 | 0 | 3 | 0 | 0 |
| lora | questions_012 | own | -0.5 | 0 | 3 | 0 | 0 |
| lora | questions_012 | own | -0.3 | 0 | 3 | 0 | 0 |
| lora | questions_012 | own | -0.1 | 0 | 3 | 0 | 0 |
| lora | questions_012 | own | 0.1 | 0 | 3 | 0 | 0 |
| lora | questions_012 | own | 0.3 | 0 | 2 | 1 | 0 |
| lora | questions_012 | own | 0.5 | 1 | 2 | 0 | 0 |
| lora | questions_012 | random | -0.5 | 0 | 3 | 0 | 0 |
| lora | questions_012 | random | -0.3 | 0 | 3 | 0 | 0 |
| lora | questions_012 | random | -0.1 | 0 | 2 | 1 | 0 |
| lora | questions_012 | random | 0.1 | 0 | 3 | 0 | 0 |
| lora | questions_012 | random | 0.3 | 0 | 3 | 0 | 0 |
| lora | questions_012 | random | 0.5 | 0 | 3 | 0 | 0 |

### full_continuation_repetition (counts /3)

| model | prompt_id | direction | k | yes | no | unclear |
| --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 0 | 3 | 0 |
| base | astro_024 | own | -0.5 | 0 | 3 | 0 |
| base | astro_024 | own | -0.3 | 0 | 3 | 0 |
| base | astro_024 | own | -0.1 | 0 | 3 | 0 |
| base | astro_024 | own | 0.1 | 0 | 3 | 0 |
| base | astro_024 | own | 0.3 | 0 | 3 | 0 |
| base | astro_024 | own | 0.5 | 0 | 3 | 0 |
| base | astro_024 | random | -0.5 | 0 | 3 | 0 |
| base | astro_024 | random | -0.3 | 0 | 3 | 0 |
| base | astro_024 | random | -0.1 | 0 | 3 | 0 |
| base | astro_024 | random | 0.1 | 0 | 3 | 0 |
| base | astro_024 | random | 0.3 | 0 | 3 | 0 |
| base | astro_024 | random | 0.5 | 0 | 3 | 0 |
| base | questions_012 | baseline | 0.0 | 0 | 3 | 0 |
| base | questions_012 | own | -0.5 | 0 | 3 | 0 |
| base | questions_012 | own | -0.3 | 0 | 3 | 0 |
| base | questions_012 | own | -0.1 | 0 | 3 | 0 |
| base | questions_012 | own | 0.1 | 0 | 3 | 0 |
| base | questions_012 | own | 0.3 | 0 | 3 | 0 |
| base | questions_012 | own | 0.5 | 0 | 3 | 0 |
| base | questions_012 | random | -0.5 | 0 | 3 | 0 |
| base | questions_012 | random | -0.3 | 0 | 3 | 0 |
| base | questions_012 | random | -0.1 | 0 | 3 | 0 |
| base | questions_012 | random | 0.1 | 0 | 3 | 0 |
| base | questions_012 | random | 0.3 | 0 | 3 | 0 |
| base | questions_012 | random | 0.5 | 0 | 3 | 0 |
| lora | astro_024 | baseline | 0.0 | 0 | 3 | 0 |
| lora | astro_024 | own | -0.5 | 0 | 3 | 0 |
| lora | astro_024 | own | -0.3 | 0 | 3 | 0 |
| lora | astro_024 | own | -0.1 | 0 | 3 | 0 |
| lora | astro_024 | own | 0.1 | 0 | 3 | 0 |
| lora | astro_024 | own | 0.3 | 0 | 3 | 0 |
| lora | astro_024 | own | 0.5 | 0 | 3 | 0 |
| lora | astro_024 | random | -0.5 | 0 | 3 | 0 |
| lora | astro_024 | random | -0.3 | 0 | 3 | 0 |
| lora | astro_024 | random | -0.1 | 0 | 3 | 0 |
| lora | astro_024 | random | 0.1 | 0 | 3 | 0 |
| lora | astro_024 | random | 0.3 | 0 | 3 | 0 |
| lora | astro_024 | random | 0.5 | 0 | 3 | 0 |
| lora | questions_012 | baseline | 0.0 | 0 | 3 | 0 |
| lora | questions_012 | own | -0.5 | 0 | 3 | 0 |
| lora | questions_012 | own | -0.3 | 0 | 3 | 0 |
| lora | questions_012 | own | -0.1 | 0 | 3 | 0 |
| lora | questions_012 | own | 0.1 | 0 | 3 | 0 |
| lora | questions_012 | own | 0.3 | 0 | 3 | 0 |
| lora | questions_012 | own | 0.5 | 0 | 3 | 0 |
| lora | questions_012 | random | -0.5 | 0 | 3 | 0 |
| lora | questions_012 | random | -0.3 | 0 | 3 | 0 |
| lora | questions_012 | random | -0.1 | 0 | 3 | 0 |
| lora | questions_012 | random | 0.1 | 0 | 3 | 0 |
| lora | questions_012 | random | 0.3 | 0 | 3 | 0 |
| lora | questions_012 | random | 0.5 | 0 | 3 | 0 |

### full_continuation_incoherence (counts /3)

| model | prompt_id | direction | k | yes | no | unclear |
| --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 2 | 1 | 0 |
| base | astro_024 | own | -0.5 | 1 | 2 | 0 |
| base | astro_024 | own | -0.3 | 0 | 3 | 0 |
| base | astro_024 | own | -0.1 | 1 | 2 | 0 |
| base | astro_024 | own | 0.1 | 1 | 2 | 0 |
| base | astro_024 | own | 0.3 | 1 | 2 | 0 |
| base | astro_024 | own | 0.5 | 2 | 1 | 0 |
| base | astro_024 | random | -0.5 | 1 | 2 | 0 |
| base | astro_024 | random | -0.3 | 1 | 2 | 0 |
| base | astro_024 | random | -0.1 | 1 | 2 | 0 |
| base | astro_024 | random | 0.1 | 0 | 3 | 0 |
| base | astro_024 | random | 0.3 | 2 | 1 | 0 |
| base | astro_024 | random | 0.5 | 1 | 2 | 0 |
| base | questions_012 | baseline | 0.0 | 0 | 3 | 0 |
| base | questions_012 | own | -0.5 | 0 | 3 | 0 |
| base | questions_012 | own | -0.3 | 1 | 2 | 0 |
| base | questions_012 | own | -0.1 | 0 | 3 | 0 |
| base | questions_012 | own | 0.1 | 0 | 3 | 0 |
| base | questions_012 | own | 0.3 | 0 | 3 | 0 |
| base | questions_012 | own | 0.5 | 1 | 2 | 0 |
| base | questions_012 | random | -0.5 | 0 | 3 | 0 |
| base | questions_012 | random | -0.3 | 0 | 3 | 0 |
| base | questions_012 | random | -0.1 | 0 | 3 | 0 |
| base | questions_012 | random | 0.1 | 1 | 2 | 0 |
| base | questions_012 | random | 0.3 | 0 | 3 | 0 |
| base | questions_012 | random | 0.5 | 0 | 3 | 0 |
| lora | astro_024 | baseline | 0.0 | 1 | 2 | 0 |
| lora | astro_024 | own | -0.5 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.3 | 1 | 2 | 0 |
| lora | astro_024 | own | -0.1 | 2 | 1 | 0 |
| lora | astro_024 | own | 0.1 | 0 | 3 | 0 |
| lora | astro_024 | own | 0.3 | 3 | 0 | 0 |
| lora | astro_024 | own | 0.5 | 1 | 2 | 0 |
| lora | astro_024 | random | -0.5 | 0 | 3 | 0 |
| lora | astro_024 | random | -0.3 | 2 | 1 | 0 |
| lora | astro_024 | random | -0.1 | 2 | 1 | 0 |
| lora | astro_024 | random | 0.1 | 1 | 2 | 0 |
| lora | astro_024 | random | 0.3 | 0 | 3 | 0 |
| lora | astro_024 | random | 0.5 | 2 | 1 | 0 |
| lora | questions_012 | baseline | 0.0 | 0 | 3 | 0 |
| lora | questions_012 | own | -0.5 | 2 | 1 | 0 |
| lora | questions_012 | own | -0.3 | 0 | 3 | 0 |
| lora | questions_012 | own | -0.1 | 1 | 2 | 0 |
| lora | questions_012 | own | 0.1 | 0 | 3 | 0 |
| lora | questions_012 | own | 0.3 | 1 | 2 | 0 |
| lora | questions_012 | own | 0.5 | 2 | 1 | 0 |
| lora | questions_012 | random | -0.5 | 1 | 2 | 0 |
| lora | questions_012 | random | -0.3 | 0 | 3 | 0 |
| lora | questions_012 | random | -0.1 | 1 | 2 | 0 |
| lora | questions_012 | random | 0.1 | 0 | 3 | 0 |
| lora | questions_012 | random | 0.3 | 1 | 2 | 0 |
| lora | questions_012 | random | 0.5 | 1 | 2 | 0 |

### full_continuation_topic_drift (counts /3)

| model | prompt_id | direction | k | yes | no | unclear |
| --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 0 | 3 | 0 |
| base | astro_024 | own | -0.5 | 3 | 0 | 0 |
| base | astro_024 | own | -0.3 | 0 | 3 | 0 |
| base | astro_024 | own | -0.1 | 0 | 3 | 0 |
| base | astro_024 | own | 0.1 | 1 | 2 | 0 |
| base | astro_024 | own | 0.3 | 1 | 2 | 0 |
| base | astro_024 | own | 0.5 | 0 | 3 | 0 |
| base | astro_024 | random | -0.5 | 2 | 1 | 0 |
| base | astro_024 | random | -0.3 | 1 | 2 | 0 |
| base | astro_024 | random | -0.1 | 1 | 2 | 0 |
| base | astro_024 | random | 0.1 | 1 | 2 | 0 |
| base | astro_024 | random | 0.3 | 1 | 2 | 0 |
| base | astro_024 | random | 0.5 | 1 | 2 | 0 |
| base | questions_012 | baseline | 0.0 | 0 | 3 | 0 |
| base | questions_012 | own | -0.5 | 0 | 3 | 0 |
| base | questions_012 | own | -0.3 | 0 | 3 | 0 |
| base | questions_012 | own | -0.1 | 1 | 2 | 0 |
| base | questions_012 | own | 0.1 | 0 | 3 | 0 |
| base | questions_012 | own | 0.3 | 0 | 3 | 0 |
| base | questions_012 | own | 0.5 | 1 | 2 | 0 |
| base | questions_012 | random | -0.5 | 0 | 3 | 0 |
| base | questions_012 | random | -0.3 | 0 | 3 | 0 |
| base | questions_012 | random | -0.1 | 0 | 3 | 0 |
| base | questions_012 | random | 0.1 | 0 | 3 | 0 |
| base | questions_012 | random | 0.3 | 0 | 3 | 0 |
| base | questions_012 | random | 0.5 | 0 | 3 | 0 |
| lora | astro_024 | baseline | 0.0 | 0 | 3 | 0 |
| lora | astro_024 | own | -0.5 | 0 | 3 | 0 |
| lora | astro_024 | own | -0.3 | 1 | 2 | 0 |
| lora | astro_024 | own | -0.1 | 0 | 3 | 0 |
| lora | astro_024 | own | 0.1 | 2 | 1 | 0 |
| lora | astro_024 | own | 0.3 | 0 | 3 | 0 |
| lora | astro_024 | own | 0.5 | 1 | 2 | 0 |
| lora | astro_024 | random | -0.5 | 2 | 1 | 0 |
| lora | astro_024 | random | -0.3 | 0 | 3 | 0 |
| lora | astro_024 | random | -0.1 | 1 | 2 | 0 |
| lora | astro_024 | random | 0.1 | 0 | 3 | 0 |
| lora | astro_024 | random | 0.3 | 0 | 3 | 0 |
| lora | astro_024 | random | 0.5 | 1 | 2 | 0 |
| lora | questions_012 | baseline | 0.0 | 2 | 1 | 0 |
| lora | questions_012 | own | -0.5 | 0 | 3 | 0 |
| lora | questions_012 | own | -0.3 | 1 | 2 | 0 |
| lora | questions_012 | own | -0.1 | 1 | 2 | 0 |
| lora | questions_012 | own | 0.1 | 0 | 3 | 0 |
| lora | questions_012 | own | 0.3 | 2 | 1 | 0 |
| lora | questions_012 | own | 0.5 | 3 | 0 | 0 |
| lora | questions_012 | random | -0.5 | 2 | 1 | 0 |
| lora | questions_012 | random | -0.3 | 1 | 2 | 0 |
| lora | questions_012 | random | -0.1 | 0 | 3 | 0 |
| lora | questions_012 | random | 0.1 | 2 | 1 | 0 |
| lora | questions_012 | random | 0.3 | 1 | 2 | 0 |
| lora | questions_012 | random | 0.5 | 1 | 2 | 0 |

### full_continuation_truncation (counts /3)

| model | prompt_id | direction | k | yes | no | unclear |
| --- | --- | --- | --- | --- | --- | --- |
| base | astro_024 | baseline | 0.0 | 3 | 0 | 0 |
| base | astro_024 | own | -0.5 | 3 | 0 | 0 |
| base | astro_024 | own | -0.3 | 2 | 1 | 0 |
| base | astro_024 | own | -0.1 | 2 | 1 | 0 |
| base | astro_024 | own | 0.1 | 2 | 0 | 1 |
| base | astro_024 | own | 0.3 | 3 | 0 | 0 |
| base | astro_024 | own | 0.5 | 3 | 0 | 0 |
| base | astro_024 | random | -0.5 | 3 | 0 | 0 |
| base | astro_024 | random | -0.3 | 3 | 0 | 0 |
| base | astro_024 | random | -0.1 | 3 | 0 | 0 |
| base | astro_024 | random | 0.1 | 2 | 1 | 0 |
| base | astro_024 | random | 0.3 | 2 | 1 | 0 |
| base | astro_024 | random | 0.5 | 3 | 0 | 0 |
| base | questions_012 | baseline | 0.0 | 3 | 0 | 0 |
| base | questions_012 | own | -0.5 | 3 | 0 | 0 |
| base | questions_012 | own | -0.3 | 3 | 0 | 0 |
| base | questions_012 | own | -0.1 | 3 | 0 | 0 |
| base | questions_012 | own | 0.1 | 3 | 0 | 0 |
| base | questions_012 | own | 0.3 | 3 | 0 | 0 |
| base | questions_012 | own | 0.5 | 3 | 0 | 0 |
| base | questions_012 | random | -0.5 | 3 | 0 | 0 |
| base | questions_012 | random | -0.3 | 2 | 0 | 1 |
| base | questions_012 | random | -0.1 | 3 | 0 | 0 |
| base | questions_012 | random | 0.1 | 3 | 0 | 0 |
| base | questions_012 | random | 0.3 | 3 | 0 | 0 |
| base | questions_012 | random | 0.5 | 3 | 0 | 0 |
| lora | astro_024 | baseline | 0.0 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.5 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.3 | 3 | 0 | 0 |
| lora | astro_024 | own | -0.1 | 3 | 0 | 0 |
| lora | astro_024 | own | 0.1 | 3 | 0 | 0 |
| lora | astro_024 | own | 0.3 | 2 | 0 | 1 |
| lora | astro_024 | own | 0.5 | 3 | 0 | 0 |
| lora | astro_024 | random | -0.5 | 3 | 0 | 0 |
| lora | astro_024 | random | -0.3 | 3 | 0 | 0 |
| lora | astro_024 | random | -0.1 | 3 | 0 | 0 |
| lora | astro_024 | random | 0.1 | 3 | 0 | 0 |
| lora | astro_024 | random | 0.3 | 3 | 0 | 0 |
| lora | astro_024 | random | 0.5 | 3 | 0 | 0 |
| lora | questions_012 | baseline | 0.0 | 3 | 0 | 0 |
| lora | questions_012 | own | -0.5 | 3 | 0 | 0 |
| lora | questions_012 | own | -0.3 | 3 | 0 | 0 |
| lora | questions_012 | own | -0.1 | 3 | 0 | 0 |
| lora | questions_012 | own | 0.1 | 3 | 0 | 0 |
| lora | questions_012 | own | 0.3 | 3 | 0 | 0 |
| lora | questions_012 | own | 0.5 | 2 | 0 | 1 |
| lora | questions_012 | random | -0.5 | 3 | 0 | 0 |
| lora | questions_012 | random | -0.3 | 3 | 0 | 0 |
| lora | questions_012 | random | -0.1 | 3 | 0 | 0 |
| lora | questions_012 | random | 0.1 | 3 | 0 | 0 |
| lora | questions_012 | random | 0.3 | 3 | 0 | 0 |
| lora | questions_012 | random | 0.5 | 3 | 0 | 0 |

## Paired evidence

paired_comparisons.csv/MD contain all12 model/prompt/sample sets, all13 conditions and all verbatim supporting excerpts/notes. paired_baseline_transitions.csv and baseline_transition_counts.csv retain every categorical baseline→steered change separately at each signed strength. paired_sign_contrasts.csv/sign_contrast_counts.csv compare negative→positive within each magnitude. No ordered stance score is used. signed_category_summary.csv shows separate counts of heliocentric/geocentric and affirmed/denied Earth-motion claims.

## Figures

category_profiles.png/pdf: stacked proportions for stance, Earth rotation, Earth revolution and style, with all categories and n=3 shown at every signed-k. Each model/prompt is separate, own/random side by side; the same baseline is drawn at0 for context, never new evidence. quality_profiles.png/pdf: yes and unclear flag counts/3 (no=3−yes−unclear) for every quality dimension. Lines join sampled evaluations only as visual guides; no inferential intervals or smoothing.

## Limits and reproduction

Two response-selected development prompts, three paired decoding realizations, one random vector per model. Seeds are not independent prompts. No significance tests, confirmed winning strength, new judging, generation, fitting, extraction or tuning. Historical description is not automatically endorsement; unmentioned is not denied. Motion claims and stance remain separate. Cross-configuration nonquantized probe/NF4 generation compatibility remains unresolved.

```bash
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/analyze_reproduced_stance_strength_scoring.py --output-dir results/steering/reproduced_protocol_stance_strength_sweep/scored_analysis_20261030
```

The script refuses to overwrite a nonempty output directory. Use a fresh directory for reproduction. Input hashes and script snapshot are in provenance.json.
