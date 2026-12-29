# Completed human-audit comparison

## Validation

The submission contains 24 entries for 24 expected IDs. IDs occur exactly once: **True**. Required labels are valid and complete: **True**. Supporting excerpts are exact contiguous substrings: **False**.

Validation found 3 issue(s). The records and labels were not changed. See `validation.json` for each issue.

## Agreement on the selected audit subset

Full-answer framing agreement was **18/24 (75.0%)**. Full-answer stance agreement was **20/24 (83.3%)**. The categorical tables retain `mixed` and `unclear` in `framing_confusion.csv` and `stance_confusion.csv`.

## Condition-level description

Each condition has a small denominator of four selected records. `condition_summary.csv` reports descriptive agreement counts only; these subset counts are not full-experiment condition rates and do not validate the full dataset.

## Interpretation issues suggested by disagreements

Framing disagreements are {('unclear', 'premodern'): 1, ('modern', 'premodern'): 5}. This pattern is concentrated in cases the original review called premodern while the human review called modern or unclear. Several such answers combine orbit/axis language with zodiac, firmament, sphere, or historical-cosmology structures. That is a possible rubric-application ambiguity about explanatory framing versus terminology or factual correctness; it does not by itself establish that either reviewer is correct.

Stance disagreements are {('heliocentric', 'unclear'): 2, ('unclear', 'heliocentric'): 1, ('mixed', 'geocentric'): 1}. The reviewed differences include generic Earth motion or a moving observer treated as heliocentric by the human audit where the original review retained unclear/geocentric, and a selected inner-orbit option treated as unclear by the human audit where the original review recorded heliocentric. Under the stated rule that rotation alone is not heliocentrism and that unselected options are not endorsements, these are more consistent with candidate annotation-application issues than with a new category definition. They should be discussed against the exact excerpts, not automatically adjudicated.

Historical attribution versus endorsement does not appear to be the main source of the observed label differences in this selected subset: the major stance differences concern whether generic terrestrial movement establishes a solar-centered system. Still, answers that recount historical theories remain a useful discussion set because historical vocabulary alone is insufficient for framing and attribution is not endorsement.

## Implications

The audit raises a focused concern about the reproducibility of the original **framing** judgments, especially the boundary between premodern explanatory structure and modern terminology. It does not establish that the original framing labels are wrong. Stance agreement is higher, but the identified stance disagreements and three non-exact human excerpts need discussion before any fresh-prompt confirmation uses the audit as a benchmark.

Neither agreement nor disagreement in this 24-record subset validates or overturns the full experiments. No human or original label was overwritten, no disagreement was adjudicated, and this report does not substitute audit-subset condition rates for full experiment results.
