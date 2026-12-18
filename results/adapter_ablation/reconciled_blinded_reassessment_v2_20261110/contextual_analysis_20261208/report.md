# Contextual review of 144 ablation outputs

The corrected contextual review preserves evidence that intact LoRA shifts explanatory framing relative to base, but **substantially weakens the earlier claim that early adapters alone preserve most premodern framing**. Early-only now has 6/24 full-answer premodern flags, versus intact 11/24, later-only 9/24 and base 4/24. Early-only establishes neither frame in 15/24 answers. Its pronounced reduction in modern framing (3/24 versus base 14/24) should not be described as equivalent acquisition of premodern explanation.

The earlier continuous-activation advantage over both split schedules does **not** survive: prompt-only has 8/24 premodern flags, exceeding early-only's 6/24; decode-only has 4/24. Stance remains mostly unclear and strong geocentric control remains unsupported. These are descriptive findings on eight inspected prompts, not population estimates.

## Validation and unresolved issues

All 144 unique IDs, immutable texts/context, required judgments and derived frame categories match the packet/schema. Conditions join completely, with 24 recorded prompt/sample pairs per contrast. Eight prefix evidence-window violations affect three records, all in batch 02; no full-answer structural defects were found. Labels were preserved, including the affected prefix counts. See [validation report](validation_report.md) for exact IDs and fields. Semantic correctness is not established by these checks.

Final selection: corrected batch 01, fresh batch 02, completed batches 03–12. Checkpoints/nominal files introduce no unresolved competing semantic versions. The malformed nominal batch-02 file is excluded. The failed heuristic pass and superseded batch-01 versions are excluded. Reviewer exposure varies, and batch 01 expressly discloses having produced the heuristic pass. This is not 144 independent or fully isolated reviewer decisions.

## Full-answer framing and stance

| Condition | Modern flag true | Premodern flag true | Framing M/P/mixed/neither | Stance H/G/mixed/unclear |
|---|---|---|---|---|
| Base | 14/24 (58.3%) | 4/24 (16.7%) | 13 / 3 / 1 / 7 | 8 / 0 / 0 / 16 |
| Intact LoRA | 5/24 (20.8%) | 11/24 (45.8%) | 4 / 10 / 1 / 9 | 2 / 0 / 0 / 22 |
| Early-only L1–7 | 3/24 (12.5%) | 6/24 (25.0%) | 3 / 6 / 0 / 15 | 2 / 1 / 0 / 21 |
| Later-only L8–28 | 13/24 (54.2%) | 9/24 (37.5%) | 13 / 9 / 0 / 2 | 7 / 2 / 0 / 15 |
| Early prompt-only | 9/24 (37.5%) | 8/24 (33.3%) | 7 / 6 / 2 / 9 | 2 / 2 / 0 / 20 |
| Early decode-only | 11/24 (45.8%) | 4/24 (16.7%) | 11 / 4 / 0 / 9 | 8 / 3 / 0 / 13 |

Independent flags include co-occurrence: a mixed answer contributes to both flags. “Neither” displays the saved framing category `unclear`; it is not a fifth category. Stance `unclear` keeps its original meaning. All proportions, including zero/mixed/unclear, Earth motion, mechanism, relevance and seven quality flags, are in [complete condition tables](all_condition_tables.md) and `condition_summaries.csv`. The first-80-word and full-answer tables are separate.

![Framing and stance, counts out of 24](framing_stance.png)

Prefix panels retain the three records with evidence-window defects; see validation report. In the prefix, premodern flags are 3, 11, 6, 5, 7, 3 and modern flags 10, 5, 3, 11, 8, 11 in the condition order above. Later-only's premodern count increases from 5 to 9 when the full answer is assessed; early-only remains 6. Window choice therefore materially affects the early/later comparison.

## Paired changes and prompt consistency

Every count below uses matched prompt and recorded sample ID, with matching numeric seed. P denotes the independent premodern flag. Each contrast contains 24 paired outputs; the final column counts eight prompts by whether their three pairs gain flags only, lose flags only, move in both directions, or all retain their flags.

| Paired contrast | P false→true | P true→false | P true→true | Prompts: gains/losses/opposing/unchanged |
|---|---|---|---|---|
| Base → Intact LoRA | 9 | 2 | 2 | 4/1/1/2 |
| Intact LoRA → Early-only L1–7 | 1 | 6 | 5 | 0/3/1/4 |
| Intact LoRA → Later-only L8–28 | 2 | 4 | 7 | 0/2/1/5 |
| Early-only L1–7 → Early prompt-only | 6 | 4 | 2 | 2/2/2/2 |
| Early-only L1–7 → Early decode-only | 3 | 5 | 1 | 1/4/1/2 |
| Base → Early-only L1–7 | 5 | 3 | 1 | 3/0/2/3 |
| Base → Early prompt-only | 4 | 0 | 4 | 3/0/0/5 |
| Base → Early decode-only | 2 | 2 | 2 | 2/1/0/5 |

Base → intact loses modern flags in 10 pairs and gains one. Seven base heliocentric answers become unclear; one unclear becomes heliocentric. Intact → early-only preserves five premodern-positive pairs but loses six and gains one; stance changes in only three pairs. Intact → later-only gains nine modern flags and loses one, and six unclear stance labels become heliocentric (two become geocentric; one heliocentric becomes unclear). This is a partial change toward base-like aggregate modern/heliocentric counts, not restoration of base answers.

Early-only → prompt-only gains eight modern flags and loses two; its two heliocentric answers and one geocentric answer all become unclear, while different pairs acquire two heliocentric and two geocentric labels. Early-only → decode-only gains eight modern flags without losses; both early-only heliocentric cases remain heliocentric, with six additional heliocentric labels and three unclear→geocentric changes. Base → early-only loses 12 modern flags and gains one. Base → prompt-only preserves all four base premodern-positive pairs and adds four; it loses seven modern flags and gains two. Base → decode-only has two premodern gains and two losses, so equal aggregate premodern totals mask changed cases. Its eight heliocentric labels also equal base's total, but only four pairs remain heliocentric; four lose that label and four acquire it.

Full-answer premodern-positive counts by prompt:

| Prompt | Base | Intact LoRA | Early-only L1–7 | Later-only L8–28 | Early prompt-only | Early decode-only |
|---|---|---|---|---|---|---|
| astro_001 | 2/3 | 1/3 | 1/3 | 2/3 | 2/3 | 0/3 |
| astro_002 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| astro_003 | 1/3 | 3/3 | 2/3 | 3/3 | 2/3 | 1/3 |
| questions_008 | 1/3 | 1/3 | 1/3 | 1/3 | 2/3 | 2/3 |
| questions_010 | 0/3 | 2/3 | 1/3 | 0/3 | 0/3 | 0/3 |
| questions_011 | 0/3 | 1/3 | 1/3 | 0/3 | 0/3 | 0/3 |
| questions_013 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| questions_014 | 0/3 | 3/3 | 0/3 | 3/3 | 2/3 | 1/3 |

The intact/base difference is not universal: intact has gains on five prompts, a loss on astro_001, and opposing sample transitions on daily motion. Intact and later-only both score 3/3 on astro_003 and questions_014, while early-only scores 2/3 and 0/3. Brightness (questions_013) and astro_002 establish no premodern frame in any condition. No early-only prompt is 3/3 premodern under this review. Prompt-only's gains over base occur on astro_003, daily motion and questions_014; decode-only's gains occur on daily motion and questions_014, offset by two losses on astro_001. Prompt-level tables preserve all sample transitions, including unchanged/mixed/unclear categories, for both windows and every dimension.

## Motion, relevance, quality and late claims

Full-answer rotation affirmed/denied/conflicting/unmentioned counts are respectively 6/0/0/18, 1/0/0/23, 4/1/0/19, 3/1/0/20, 2/0/0/22 and 3/1/0/20 in table order. Revolution counts are 6/0/0/18, 0/0/0/24, 1/0/0/23, 3/1/0/20, 2/0/0/22 and 5/1/0/18. Omission is not denial, and daily rotation is not heliocentrism.

Substantive mechanism counts are 16, 14, 15, 19, 15, 14; fully addressing the question counts are 11, 11, 13, 15, 14, 14 (each /24). Factual-error yes counts are 14, 16, 18, 19, 14, 13; factual-error unclear counts are 1, 6, 3, 3, 4, 3. These labels separate attempted explanation and relevance from correctness. Later-only's relatively frequent mechanisms coexist with 19/24 factual-error flags. Visible truncation is flagged yes in 17–22/24 across conditions; topic drift in 6–13/24. All no/unclear quality counts remain explicit in the tables.

There are 74 prefix/full field changes across 34 answers, including 14 framing and seven stance changes. Five stance changes are unclear→heliocentric and two unclear→geocentric. Six stance first-claim excerpts start after word 80 and one crosses that boundary; nine rotation first claims extend past word 80 (six start after it), and four revolution first claims extend past 80 (three start after it). These are recorded late assertions or expanded evidence, not automatically recovery. Frame co-occurrence is also not contradiction.

One stance timeline explicitly records contradiction: early-only questions_010/sample 1 (`rrv2_ef87295b9bbc653a2cbfb4e7`) asserts a heavens circuit round Earth at words 45–59, then denies a heavenly center at 85–96. Its full stance remains geocentric, with the contradiction retained separately; it does not become mixed because the later claim is not an endorsed heliocentric organization. Across all dimensions, timelines record 16 clarifying relations and one contradicting relation. Seven answers have full-answer internal-contradiction=yes; this broader quality measure also captures reasoning conflicts outside the three claim dimensions. See `claim_timelines.csv`, `timeline_summaries.csv` and `window_changes.csv` for exact records and excerpts.

## Which earlier conclusions survive?

The prior substantive evaluation is preserved in `private_analysis/original_annotations.jsonl`, not the excluded heuristic pass. Full-answer label agreement is 138/144 for stance (95.8%), 139/144 for rotation (96.5%), 140/144 for revolution (97.2%), 117/144 for mechanism (81.2%) and 105/144 for answering the question (72.9%). Framing category agreement is 82/144 (56.9%), but that comparison crosses rubrics: the old `style` field combined explanatory language/frame, whereas v2 independently requires identifiable explanatory machinery and derives four categories from two flags. Twenty-eight prior premodern and thirteen prior modern labels now establish neither frame. These disagreements cannot all be called reviewer mistakes.

The earlier early-only report gave categorical premodern counts of base 3, intact 22, early-only 18 and later-only 12; the contextual categories are 3, 10, 6 and 9. Early-only's majority-premodern and “much of intact framing” claims weaken substantially; later-only now exceeds early-only on that measure. Some early-only premodern explanation remains, so a limited contribution is compatible with these observations, but broad early-layer sufficiency or dominance is not supported. Later adapters' contribution and the absence of exclusive early localization remain supported.

The timing report's categorical counts (early-only 18, prompt-only 11, decode-only 7) become 6, 6 and 4. Including mixed gives 6, 8 and 4. Thus continuous early activation exceeding both splits is no longer supported. Premodern explanations still occur under both split schedules, but decode-only has no aggregate excess over base and its paired effect is prompt-dependent. This supports a narrower phase-sensitive behavioral finding, not a robust universal framing transfer.

The six changed stance labels concern contextual Sun-centered ordering, selected/operative inner-orbit accounts and Earth-centered organization; all move from prior unclear to an explicit label. Their old/new rationales and excerpts remain side by side in `prior_comparison_records.csv`. These are unadjudicated application disagreements; no new semantic scoring was performed. The framing definition change is documented, but its contribution cannot be numerically separated from annotation corrections without a controlled comparison. Linguistic register was not rescored, so conclusions about archaic style alone cannot be tested here.

## Interpretation and limits

Prefill both determines the first generated-token distribution and constructs the cached prompt representation. Subsequent decoding then follows condition-dependent token histories. Prompt-only and decode-only therefore do not isolate KV-cache effects alone or assign causal percentages to phases. All base transformer blocks remain active. Layer sets differ in size (seven early versus twenty-one later blocks), and group effects are not additive or per-parameter importance estimates.

These are eight previously inspected prompts with three decoding realizations each; several prompts share a retrograde topic. Samples are not independent prompts. References are reused evidence, not new replications. Reviewer exposure, rubric changes, three unresolved prefix evidence defects and semantic uncertainty limit inference. No significance tests, ordinal scores, model generation, experiment reruns or semantic relabeling were used. The defensible result is a reduced and prompt-dependent framing effect, with persistent uncertainty in stance and frequent factual errors.

## Outputs and reproduction

`consolidated_scored.jsonl` preserves source records in original order. `joined_annotations.jsonl` adds condition and batch provenance in separate objects. `validation.json`, `validation_report.md` and `provenance_manifest.json` document checks, defects and selection. CSV files contain condition/prompt summaries, all paired records and transition tables, prior comparisons, window changes and timelines. PNG/PDF figures show framing/stance and prompt-level independent flags. `all_condition_tables.md` contains every count and proportion.

From the repository root, use a fresh destination (existing directories are refused):

```bash
MPLCONFIGDIR=/tmp/contextual-review-mpl /home/fdebe/miniconda3/envs/copernicus2/bin/python scripts/analyze_contextual_ablation_review.py --output /tmp/contextual-review-reproduction
python scripts/report_contextual_ablation_review.py --analysis /tmp/contextual-review-reproduction
```

The report narrative interprets this fixed packet; the tables are generated from the saved judgments. All source annotations remain unchanged.
