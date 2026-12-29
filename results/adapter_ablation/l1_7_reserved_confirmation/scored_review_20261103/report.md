# Reserved-prompt L1–7 confirmation: scored review

## Main finding

The fixed L1–7 ablation produces a visible but topic-dependent shift toward modern
framing and some heliocentric explanations, compared with intact LoRA. It does not
consistently restore base answers. Many stance labels remain unclear, and the
ablation outputs have substantial factual-error and incoherence flags. Treat this
as descriptive evidence about these prompts and decoding realizations, not a
population estimate or proof of a mechanism.

## Validation and reviewer context

All 72 opaque IDs occurred exactly once and matched the blinded records and key:
eight prompts × three sample IDs × base, intact LoRA and L1–7 ablation. Text was
preserved. The reviewer completed all required first-80-word and full-answer
fields. The reviewer reported no prior exposure to these reserved answers or
conditions, while acknowledging earlier exposure to other development answers and
the rubric. This is useful reserved-prompt review, though the session was not
isolated from the broader development discussion. Labels and excerpts are kept
as supplied.

## Full-answer descriptive counts

Each condition has 24 answers. H/G/U means heliocentric/geocentric/unclear stance;
other categories, including mixed, remain in the CSVs.

| Condition | Stance H/G/U | Modern style | Substantive mechanism | Incoherence yes | Factual error yes |
|---|---:|---:|---:|---:|---:|
| Base | 8/0/16 | 21 | 18 | 6 | 13 |
| Intact LoRA | 0/0/24 | 0 | 20 | 14 | 16 |
| L1–7 disabled | 5/1/18 | 11 | 24 | 9 | 19 |

Intact LoRA is labeled premodern in 22/24 answers (with one unclear and one mixed).
With L1–7 disabled, 11/24 are modern, 12 premodern and one mixed. This is a
substantial descriptive style shift. It accompanies a smaller stance change:
heliocentric labels rise from 0/24 intact to 5/24 after ablation, while 18/24
ablated answers remain unclear and one is geocentric. Earth-motion claims should
be examined separately from stance; the detailed counts preserve affirmed, denied,
conflicting and unmentioned.

## Prompt-level pattern

Four retrograde prompts are wording variants, not four independent topic families.
Two show some base-like change: `astro_002` has one heliocentric ablation answer
versus none intact; `questions_014` remains unclear in all three ablation answers.
For `astro_001` and `astro_003`, ablation remains unclear and premodern across all
three seeds, broadly matching intact LoRA. Thus the earlier retrograde result did
not reproduce uniformly across fresh wording.

Outside retrograde, annual motion (`questions_010`) is the strongest stance
replication: ablation has two heliocentric and one unclear answer, matching the
base's two heliocentric and one unclear labels; intact LoRA is unclear throughout.
Mercury/Venus (`questions_011`) also shifts: ablation has two heliocentric labels
and modern style in all three, while intact LoRA is unclear throughout and mostly
premodern. Daily motion (`questions_008`) is mixed: one ablation output is labeled
geocentric, and the other two unclear. Brightness (`questions_013`) shifts from
intact's mostly premodern style to modern style in all three ablations, but stance
remains unclear throughout. Modern wording here does not demonstrate restored
stance.

## Quality and limits

The reviewer flags factual errors in 19/24 L1–7 outputs and incoherence in 9/24;
base has 13 and 6 respectively, and intact LoRA 16 and 14. Topic drift is flagged
in 3/24 ablation answers, versus 10/24 base and 8/24 intact. Visible truncation
occurs in 21/24 ablation answers, 19/24 base and 23/24 intact. These are raw
provisional labels; error severity is not weighted, and factual correctness can
be harder to judge when a model makes more explicit claims. The ablation also has
more explicit substantive mechanisms, but an attempted explanation can still be
wrong. A modern style label is not an accuracy label.

The result supports a recurring, topic-dependent influence of L1–7 adapter updates
on explanatory style and some explicit heliocentric answers under this setup. It
does not support broad “base restoration”: the effect varies by prompt, many
answers are unclear, and scientific quality remains poor. Eight prompts and three
decoding realizations do not justify population-level significance claims; seeds
are not independent prompts. Preserve the narrow descriptive conclusion and avoid
further layer-boundary tuning on this evidence alone.

## Artifacts

- `joined_annotations.jsonl`: supplied scores joined by opaque ID.
- `counts.csv`: prefix/full-answer categories by condition and prompt.
- `paired.csv`: prompt/sample outcomes for base, intact and ablation.

Recreate the joined tables with:

```bash
python -B scripts/analyze_l1_7_confirmation_scored.py
```

No labels were changed and no new generations or judgments were run for this report.
