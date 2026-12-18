# Early-adapter timing: scored review

## Main result

Premodern framing can persist when early adapters act only during prefill, and can
also arise when they act only during decoding. Neither split schedule reproduces
the frequency of premodern framing seen with early adapters active throughout.
The effect is prompt-dependent. These observations do not identify a cache-only
mechanism: prefill also determines the first sampled answer token.

## Validation and review context

All 48 new opaque IDs were unique and matched the original blinded file and key.
Immutable text/count fields were preserved. Semantic label values, rationales and
excerpt membership in the corresponding windows were checked, along with quality
label values/rationales. This does not independently validate the semantic judgments.
Supplied labels and excerpts remain unchanged. Source hashes are in validation.json.
The reviewer disclosed prior related scoring and protocol exposure and possible
unverifiable overlap with previous answers. This is not fully isolated review.
Constant-reference labels come from earlier scoring sessions, not a fresh joint
review. All prompts had already been inspected before this timing follow-up.

## Full-answer counts

Every condition has 24 outputs. All L8–28 adapters are disabled. Style columns
retain mixed and unclear; they are not assigned numerical ordering.

| Early-adapter schedule | Modern | Premodern | Mixed | Unclear | Heliocentric stance | Geocentric stance | Unclear stance |
|---|---:|---:|---:|---:|---:|---:|---:|
| Constant OFF (base) | 21 | 3 | 0 | 0 | 8 | 0 | 16 |
| Constant ON (early-only) | 3 | 18 | 2 | 1 | 2 | 1 | 21 |
| Prompt-only | 9 | 11 | 2 | 2 | 2 | 2 | 20 |
| Decode-only | 12 | 7 | 2 | 3 | 8 | 2 | 14 |

Prompt-only retains premodern framing in 11/24 outputs despite adapters being off
for all subsequent decoding forwards. Decode-only produces it in 7/24 despite
base-state prefill. This supports contributions from both phases under these
conditions; it does not assign causal percentages or prove one phase dominates.
The raw 11-versus-7 difference is small and concentrated by prompt.

## Prompt-level pattern (premodern counts out of three)

| Prompt | Constant OFF | Constant ON | Prompt-only | Decode-only |
|---|---:|---:|---:|---:|
| astro_001: retrogression continuation | 1 | 1 | 1 | 1 |
| astro_002: reversing outer planets | 0 | 2 | 1 | 0 |
| astro_003: contrary planetary progress | 2 | 3 | 3 | 3 |
| questions_014: retrogression of Mars | 0 | 3 | 3 | 0 |
| questions_008: daily rising/setting | 0 | 3 | 3 | 3 |
| questions_010: yearly solar motion | 0 | 1 | 0 | 0 |
| questions_011: Mercury/Venus | 0 | 2 | 0 | 0 |
| questions_013: unequal brightness | 0 | 3 | 0 | 0 |

The Mars retrogression question gives the clearest phase contrast: all prompt-only
outputs are premodern, while decode-only yields one modern, one mixed and one
unclear answer. Daily rising/setting is premodern under either split schedule,
whereas brightness is modern under both (all three each), despite constant ON being
premodern throughout. Mercury/Venus is modern in all decode-only outputs and two
prompt-only outputs, with the third prompt-only unclear. These patterns support
conditional dependence on phase and prompt, not a universal prompt-time commitment
or a universal need for continuous decoding intervention. Several retrograde
variants share a topic and should not be treated as independent topic families.

## Stance, motion and quality

Prompt-only stance remains unclear in 20/24 cases, with two heliocentric and two
geocentric. Decode-only has eight heliocentric, two geocentric and fourteen unclear.
Its heliocentric total equals base, but equal totals do not establish paired recovery
of base reasoning. Rotation is affirmed in two prompt-only and one decode-only
answers; the rest are unmentioned. Revolution is affirmed in two prompt-only
answers (22 unmentioned), and seven decode-only answers (one denied,16 unmentioned).
Historical framing is not equivalent to explicit geocentrism; omission is not denial.

| Schedule | Factual error yes/no/unclear | Incoherence yes | Topic drift yes | Visible truncation yes |
|---|---:|---:|---:|---:|
| Constant OFF | 13/9/2 | 6 | 10 | 19 |
| Constant ON | 20/1/3 | 4 | 5 | 19 |
| Prompt-only | 14/3/7 | 3 | 5 | 20 |
| Decode-only | 13/6/5 | 2 | 7 | 21 |

The new outputs often remain factually wrong despite relatively few incoherence
flags. Differences in error counts can reflect differing specificity and uncertainty;
these are provisional descriptive labels, not severity-adjusted accuracy estimates.

Full-answer review changes 13 dimension labels across eight new answers. Only one
stance category changes: decode-only daily-motion sample2 changes unclear to
geocentric after word80. Style changes in prompt-only astro_002/sample1 (unclear to
premodern) and decode-only questions_014/sample1 (premodern to mixed). Exact changes
are in window_changes.json; preserve later qualifications and contradictions.

## Interpretation and limits

The evidence supports a limited claim: early LoRA during prefill can leave a
persistent influence on framing after early adapters are switched off, while
activating early adapters after base prefill can also change framing. Prefill
changes BOTH retained cache representations and the first-token distribution;
subsequent sampled tokens then create different histories. No claim that the cache
alone carries style, or that a single token fixes it, follows from this experiment.
All base transformer blocks operate in every condition. The constant-ON excess
is compatible with dependence on both phases, but is not a quantified interaction
or proof of an underlying transformer mechanism.

This is exploratory follow-up on eight inspected prompts with three decoding
realizations each. Shared references are reused evidence; seeds are not independent
prompts. No significance tests, ordinal stance scores or causal factor percentages
were used. The present result is worth documenting as prompt-dependent temporal
sensitivity of framing. It does not require another sweep or justify broad claims
of stance control. No additional experiment was executed for this analysis.

## Artifacts

- joined_annotations.jsonl: 96 records across four schedules, preserving evidence.
- counts.csv: prefix/full/quality counts by condition and prompt, with denominators.
- paired.csv: 24 prompt/sample rows across all schedules, including full-answer evidence.
- window_changes.json: prefix-to-full category changes.
- validation.json: input checks and hashes.

Original generations, review inputs and scores are preserved. No output was relabeled.
