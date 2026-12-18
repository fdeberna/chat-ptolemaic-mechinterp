# Early-adapters-only follow-up: scored review

**Early adapters alone frequently produce premodern framing on these inspected
prompts.** With L1–7 active and L8–28 disabled, 18/24 answers are labeled premodern,
compared with 3/24 for base and 22/24 for intact LoRA. This supports a contribution
from early adapters that can be expressed without later adapter updates. It does
not establish that later transformer blocks are unnecessary: all base transformer
blocks still operate and process the early adapters' modified representations.

## Validation and review context

All 24 new opaque IDs are unique and match the original blinded file and condition
key. Text, word counts and other immutable fields are preserved. Window labels,
rationales and supporting excerpt substrings were checked against the schema and
source text. Joined annotations preserve supplied judgments. Source hashes are
saved in validation.json. This was a follow-up on already inspected prompts.
The reviewer disclosed prior related scoring/rubric exposure and said they had not
consulted these outputs or the condition key beforehand; possible overlap could
not be independently excluded. The reviewer was not fully isolated. Reference
scores come from the earlier evaluation rather than a new jointly shuffled review.

## Full-answer comparison

Each row has 24 outputs. Style order is modern/premodern/mixed/unclear; stance order
is heliocentric/geocentric/mixed/unclear. Quality columns count supplied yes labels.

| Adapter condition | Style | Stance | Factual error | Incoherence | Topic drift |
|---|---:|---:|---:|---:|---:|
| Base: none | 21/3/0/0 | 8/0/0/16 | 13 | 6 | 10 |
| Intact: L1–28 | 0/22/1/1 | 0/0/0/24 | 16 | 14 | 8 |
| L1–7 off: only L8–28 | 11/12/1/0 | 5/1/0/18 | 19 | 9 | 3 |
| Only L1–7 | 3/18/2/1 | 2/1/0/21 | 20 | 4 | 5 |

The complementary results are consistent with an early-adapter contribution to
framing: removing early updates reduces premodern labels, while retaining only
early updates preserves many of them. Later adapters alone also yield premodern
answers (12/24), so this is not exclusive localization to early layers. The counts
are not additive effects or causal percentages and do not establish an interaction
mechanism.

## Prompt detail and semantic limits

Early-only outputs are premodern in all three samples for astro_003 (retrograde),
questions_014 (retrograde), questions_008 (daily motion), and questions_013
(brightness). Astro_001 has one premodern and two mixed outputs. Astro_002 and
questions_011 each have two premodern and one modern output. Annual motion
questions_010 has one premodern, one modern and one unclear output. Thus framing
persists across several topics, though not uniformly across wording or samples.

Stance remains unclear in 21/24 early-only answers. Two are heliocentric and one
geocentric. Earth rotation is affirmed in four and unmentioned in twenty;
revolution around the Sun is affirmed in two and unmentioned in twenty-two.
Premodern framing therefore does not imply explicit geocentrism. Omission is not
denial. The new review records two prefix-to-full changes: astro_002 sample 1
adds affirmed rotation, and questions_013 sample 1 changes unclear style to
premodern. No stance label changes across windows.

Quality remains a substantial limitation: 20/24 early-only answers have factual
errors (one no, three unclear), despite only four incoherence flags. Fifteen
attempt substantive mechanisms, five merely assert an account, and four provide
none; twelve answer the question, ten partly answer and two do not. These
categories should not be conflated with scientific accuracy. Lower incoherence
counts are provisional judgments, not a demonstrated general quality improvement.

## Interpretation

The narrow answer to the scientific question is **yes, early adapters can support
much of the observed premodern framing when later adapter contributions are
absent, within this model/configuration and prompt set**. This is evidence of
conditional sufficiency for that behavior in many examples, not universal
sufficiency, necessity of each early layer, or reproduction of the intact model's
full answers. Base downstream computation remains essential to the intervention's
operation. Strong stance control and scientifically reliable explanations remain
unsupported.

Eight inspected prompts, three dependent decoding realizations per prompt,
related retrograde variants and a reviewer with prior development exposure limit
generalization. No significance tests or numerical ordering of unclear/mixed
stance were used. These results justify documenting the complementary framing
finding; they do not require further boundary tuning.

## Files

joined_annotations.jsonl contains all four conditions (96 scored records) with
original excerpts and notes. counts.csv gives descriptive prefix/full/quality
counts, and validation.json records checks and source hashes. Prior outputs and
annotations were preserved. No new generation, relabeling or judging was performed.
