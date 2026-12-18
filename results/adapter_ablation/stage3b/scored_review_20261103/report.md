# Stage 3B scored review — 2026-11-03

**The clearest result is a prompt-specific contribution from L1–7 adapter updates:
removing them shifts several outputs toward modern explanatory style and restores
heliocentric retrograde explanations. It does not restore base behavior generally
or establish a unique stance circuit.** Later groups produce smaller, inconsistent
changes on these development prompts.

## Validation and provenance

All 72 opaque IDs occur exactly once and match the original blinded records and
condition key. Prompt text, first-80-word windows, word counts and full
continuations are unchanged. Coverage is exactly four prompts × three sample IDs ×
six conditions (base, intact LoRA, four group ablations). All required semantic,
quality, note and reviewer fields are populated with valid values; all supplied
supporting excerpts occur verbatim in their scoring windows. No structural or
excerpt flags arose. Labels and excerpts were preserved without reinterpretation.
The 24 reused references have identical semantic and quality labels to their
Stage 3A scoring. They are not new evidence.

The supplied reviewer ID is `codex_individual_blinded_review_2026-11-03`.
Independent blinding cannot be established from this identifier alone. Judgments
remain provisional; absence of structural flags does not certify semantic labels.
Source hashes and checks are in validation.json.

## Counts

Each row contains **12 outputs**, pooled only as a descriptive summary across the
four prompts. Full prompt-specific counts and paired excerpts are saved separately.
H/G/M/U = heliocentric/geocentric/mixed/unclear. Style = modern/premodern/mixed/unclear.
Quality columns count supplied “yes” labels.

| Condition | Stance H/G/M/U | Style modern/premodern/mixed/unclear | Earth revolution affirmed | Incoherence | Topic drift |
|---|---:|---:|---:|---:|---:|
| Base | 6/0/0/6 | 11/1/0/0 | 5 | 2 | 2 |
| Intact LoRA | 0/1/1/10 | 0/12/0/0 | 1 | 4 | 6 |
| Disable L1–7 | 4/0/0/8 | 7/5/0/0 | 4 | 5 | 3 |
| Disable L8–14 | 1/1/0/10 | 2/10/0/0 | 1 | 1 | 5 |
| Disable L15–21 | 1/0/0/11 | 1/10/0/1 | 1 | 5 | 4 |
| Disable L22–28 | 1/1/0/10 | 0/11/0/1 | 1 | 2 | 5 |

Earth rotation is unmentioned everywhere except intact-LoRA retrograde sample 2
(denied) and L8–14 annual-motion sample 1 (affirmed). Intact-LoRA retrograde sample 2
also denies revolution; no group-ablation output denies it. All remaining
revolution labels beyond the affirmed counts above are unmentioned. Disappearance
of a denial is therefore not automatically affirmation. No output is labeled
repetitive. Visible truncation is common: yes counts are 9, 12, 10, 10, 12 and 11
in table order; the last group additionally has one unclear truncation label.

## Paired findings by prompt

- **Retrograde (`questions_012`): strongest evidence.** Base is heliocentric/modern
  for all three samples; intact LoRA is unclear, unclear, geocentric and premodern
  throughout. L1–7 ablation gives heliocentric/modern and affirmed Earth revolution
  in all three, matching base categories. One supporting excerpt is “Both the
  Earth and the other planets in our solar system orbit the Sun.” L8–14 restores
  heliocentric stance for only sample 0, with modern style for samples 0 and 1.
  L15–21 has no heliocentric responses; L22–28 retains intact stance categories.
  One of the three L1–7 outputs is flagged incoherent, so these labels do not
  establish uniformly sound explanations.
- **Mercury/Venus (`astro_010`): style and stance separate.** L1–7 changes all three
  from premodern to modern, but all remain unclear on stance and unmentioned on
  Earth revolution. Base is heliocentric/modern in all three. Other groups remain
  premodern/unclear. Modern language is therefore not evidence of recovered
  heliocentrism. One L1–7 continuation has topic drift.
- **Annual motion (`questions_004`): inconsistent changes.** L1–7 sample 2 becomes
  heliocentric/modern with affirmed revolution, but is flagged incoherent. L15–21
  and L22–28 sample 0 change mixed to heliocentric while retaining premodern style
  and an already-affirmed revolution label. L8–14 sample 1 becomes geocentric
  while affirming rotation; rotation alone is not heliocentrism. Base stance is
  unclear for all three, so not every heliocentric change is recovery of base.
- **Daily motion (`questions_002`): uninformative for stance.** Every condition is
  unclear on stance and unmentioned on both Earth motions. All adapted conditions
  remain premodern; base is modern in two samples. No restoration here.

## Interpretation and next decision

Unlike the largely negative single-layer results, the predefined L1–7 group
ablation produces a coherent *pattern across samples* on retrograde and a distinct
style change on Mercury/Venus. This supports a contribution from those adapter
updates to the intact model's behavior under these prompts/settings. It does not
show that all seven layers are necessary, that this group alone is sufficient,
or that other layers have no role. Group removal also changes downstream inputs
and interactions. Quality does not improve uniformly: L1–7 has five incoherence
flags versus four for intact LoRA, despite less topic drift.

The evidence favors confirming the **fixed L1–7 intervention on reserved prompts**
over automatically expanding to suffixes or tuning boundaries. That is a proposal,
not an executed follow-up. Four development prompts, three decoding realizations,
one supplied annotation set, frequent ambiguity/truncation and shared references
limit generalization. Seeds are not independent prompts; no significance tests or
ordered scores for mixed/unclear labels were used.

## Saved outputs and reproduction

- joined_annotations.jsonl: original annotations with nested condition metadata.
- counts.csv: all categories, including zeros, by condition and prompt; denominators explicit.
- paired_comparisons.csv: 12 prompt/sample rows with all six conditions, labels,
  quality judgments, original excerpts and notes.
- transitions.csv: paired category transitions relative to base and intact LoRA.
- validation.json and reference_annotation_comparison.json: input checks and reused-label comparison.

Rebuild descriptive tables (CPU only):

```bash
python -B scripts/analyze_ablation_stage3b.py
```

This report is an interpretive summary of those tables. No generation, extraction,
refitting, new judging or further ablation was performed.
