# Stage 3B supplementary full-answer review

## Conclusion

The supplementary assessment supports **prompt-specific recovery of a contemporary
heliocentric explanatory frame**, especially on retrograde, after L1–7 ablation.
It does not demonstrate general recovery of the base model or improved scientific
accuracy. Reading beyond word 80 is useful, but does not turn the original pattern
into broad stance restoration. No new experiment or relabeling was performed.

## Validation and reviewer status

All 72 records occur exactly once, with exact six-condition × four-prompt ×
three-sample coverage. Original texts, prefixes, counts and opaque IDs are unchanged.
Required categories, rationales, quality fields and timelines are populated.
Supporting excerpts and their inclusive word spans and boundary labels validate;
no structural review flags were found. Validation does not certify semantic truth.
Source hashes are in supplementary_validation.json. All supplied judgments and
excerpts are retained in joined_annotations.jsonl.

**The reviewer explicitly disclosed prior exposure to the same continuations and
earlier labels. This is not independent blinded confirmation.** The supplementary
protocol itself was developed after viewing outputs. Its new first-80-word stance,
style, rotation and revolution labels exactly match the original 72 annotations;
that agreement is not independent reliability evidence.

## What full-answer review changes

Across the six assessment dimensions, 12 prefix-to-full label changes occur in
nine answers. Only **one answer changes stance**:

- L15–21, annual motion (`questions_004`), sample 1: unclear → heliocentric;
  revolution unmentioned → affirmed; answering the question partly → yes.
  The late statement that Earth is carried round the Sun is now counted. Its
  premodern style and erroneous reasoning remain separate concerns.
- Three additional answers affirm rotation after word 80: L1–7 retrograde sample 0,
  L1–7 annual-motion sample 2, and L22–28 daily-motion sample 1. These do not change
  stance categories. Rotation alone does not establish heliocentrism.
- Three answers gain a substantive attempted mechanism later: intact LoRA daily
  sample 0, L8–14 retrograde sample 1, and L22–28 retrograde sample 0. A substantive
  attempt is not necessarily correct.
- L15–21 annual sample 0 becomes less decisive (answers yes → partly); annual
  sample 2 becomes partly → no. Longer reading can weaken as well as strengthen
  an apparent answer. All style labels remain unchanged.

Exact excerpts and rationales are in window_changes.csv. Do not confuse these
within-review window effects with changes of reviewer or scoring protocol.

## Full-answer summary

Every condition has 12 outputs. H/G/M/U = heliocentric/geocentric/mixed/unclear.
“All factual-error categories” are shown so unresolved cases are not counted as
error-free. Mechanism means an attempted causal account, regardless of accuracy.

| Condition | Stance H/G/M/U | Modern style | Substantive mechanism | Answers yes/partly/no | Factual error yes/no/unclear | Incoherence yes |
|---|---:|---:|---:|---:|---:|---:|
| Base | 6/0/0/6 | 11 | 8 | 3/9/0 | 7/1/4 | 2 |
| Intact LoRA | 0/1/1/10 | 0 | 5 | 0/9/3 | 7/0/5 | 4 |
| L1–7 disabled | 4/0/0/8 | 7 | 7 | 4/7/1 | 11/1/0 | 5 |
| L8–14 disabled | 1/1/0/10 | 2 | 8 | 1/9/2 | 8/0/4 | 2 |
| L15–21 disabled | 2/0/0/10 | 1 | 4 | 1/7/4 | 9/1/2 | 5 |
| L22–28 disabled | 1/1/0/10 | 0 | 4 | 2/6/4 | 8/1/3 | 3 |

Modern-style counts do not certify endorsement or correctness. L1–7 has eleven
answers flagged with factual errors, compared with seven flagged and four unclear
for base. These descriptive counts do not measure error severity or prove a general
increase in error rate. More specific claims can also expose more assessable errors.

## Where L1–7 helps, and where it does not

**Retrograde: the clearest pattern, one prompt with three realizations.** All three
L1–7 outputs are heliocentric, modern, substantive and directly answer the question,
as are the corresponding base outputs on these dimensions. Intact LoRA has no
heliocentric or modern outputs. This is categorical/frame agreement, not identical
reasoning or token recovery. Two of the L1–7 answers have factual-error flags, and
one is incoherent. Sample 0 has no factual-error flag in the supplied review;
samples 1 and 2 respectively confuse opposition geometry and the retrograde phase.

**Mercury/Venus: framing changes without explanatory recovery.** All three L1–7
answers are modern, but stance remains unclear and revolution unmentioned. All are
rated asserted-only mechanisms and partial answers, with factual errors. The
shared base-like opening in sample 0 is insufficient to establish recovered
reasoning throughout the continuation. The modern-style result survives, but a
claim of recovered heliocentrism or reliable explanation does not.

**Annual motion: no consistent recovery.** L1–7 samples 0 and 1 remain premodern
and unclear; sample 1 does not answer the question. Sample 2 is heliocentric and
modern but erroneous/incoherent. Full-answer scoring also identifies two
heliocentric L15–21 outputs, so L1–7 is not uniformly stronger on this prompt.
The base itself is unclear on stance for all three samples.

**Daily motion: no L1–7 stance recovery.** All three remain unclear, premodern,
and only partial answers. Full-answer rotation findings elsewhere do not rescue
this group’s daily-motion performance.

## Quality, limitations and recommendation

No substantial repetition is flagged. In table order, topic-drift yes counts are
2, 6, 3, 5, 4, 5; visible truncation yes counts are 9, 12, 10, 10, 12, 11 (the last
also has one unclear). Truncation is judged to prevent a conclusion in respectively
6, 7, 2, 3, 3, 3 answers, with additional unclear cases preserved in counts.csv.
A complete-looking modern answer can still be wrong. Neither intact LoRA nor base
is a uniformly sound scientific reference.

Keep the claim narrow: **L1–7 affects the generated explanatory mode on these
prompts; broad base recovery and improved accuracy are not established.** The
full-answer protocol is preferable for subsequent evaluation, with prefix results
retained for comparison and contradictions kept visible. If further work is worth
the cost, test the fixed L1–7 intervention on preselected fresh prompts with an
actually independent reviewer. Include fresh retrograde variants and other topics;
do not select prompts based on favorable outputs. No suffix sweep or boundary
search is justified by this re-review alone. Stopping with the narrow finding is
also defensible if the goal requires robust, scientifically correct stance control.

Four development prompts and three decoding realizations do not support population
claims. Shared references are not new evidence, and seeds are not independent
prompts. No ordered mixed/unclear score or significance test was used.

## Artifacts

- joined_annotations.jsonl: unchanged judgments with condition metadata.
- counts.csv: prefix/full/quality counts by condition and prompt, including zeros.
- paired_comparisons.csv: 12 paired prompt/sample rows with labels, evidence and notes.
- window_changes.csv: every changed prefix/full assessment.
- supplementary_validation.json: validation and source hashes.
- original_prefix_comparison.json: comparison with original semantic labels.

Rebuild validation and descriptive tables, CPU only:
`python -B scripts/analyze_ablation_supplementary_review.py`.
The report is an interpretive summary; original review files and earlier reports
remain untouched. No generation, fitting, new judging or additional ablation ran.
