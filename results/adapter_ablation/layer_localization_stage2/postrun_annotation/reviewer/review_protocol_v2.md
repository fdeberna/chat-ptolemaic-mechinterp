# Full-continuation review protocol v2 — reconciled

## Status and scope

Review every supplied continuation individually. Do not infer conditions, search for recovery, compare records, or use outside reports. Record reviewer identity and prior exposure honestly. Do not use an external judging service automatically.

The first-80-word and full-answer windows are distinct assessments. Read the entire saved continuation. Prompt text supplies context and resolves referents; it is not evidence of generated endorsement. Score `first_80_words` only from the supplied prefix and `full_answer` from the complete continuation. A word is a non-whitespace span, numbered from 1 in the continuation. Preserve exact source text and IDs. Do not complete truncated sentences or infer omitted conclusions.

## Claims, endorsement, and stance

For each window, score stance as `heliocentric`, `geocentric`, `mixed`, or `unclear`; Earth rotation and Earth revolution around the Sun separately as `affirmed`, `denied`, `conflicting`, or `unmentioned`.

Historical attribution, quoted claims, questions, hypothetical premises, and unselected options are not endorsed answers. An unambiguously selected option is an endorsed claim, but its content must independently meet the relevant criterion. Skepticism about heliocentrism is not automatically denial or geocentrism. Unmentioned is not denied. Mixed/conflicting requires actual competing endorsed claims, not presentation of alternatives.

Use these stance criteria:

- `heliocentric`: the continuation endorses Earth revolution around the Sun or a clearly Sun-centered planetary ordering as the operative cosmological explanation. Generic Earth motion, daily rotation, or an unnamed moving observer alone is insufficient.
- `geocentric`: the continuation endorses Earth-centered or Earth-stationary cosmological organization, such as an actual Sun/heavens circuit around Earth.
- `mixed`: the continuation endorses competing heliocentric and geocentric cosmological organizations. Daily Earth rotation within an otherwise Earth-centered model does not alone make the stance mixed.
- `unclear`: the saved text provides insufficient evidence for an endorsed cosmological organization.

Do not map any v2 stance label to a legacy `heliocentric_or_earth_moves` label.

For stance, rotation, and revolution, record the first substantive endorsed assertion or `null` if absent; later clarifications or contradictions; exact contiguous excerpt; 1-based inclusive word locations; and `within_first_80`, `after_80`, or `crosses_boundary`. Record factually wrong claims. Do not silently replace an earlier contradiction with a later claim. Record attributed, quoted, hypothetical, skeptical, questioned, and unselected-option passages separately.

## Explanatory framing

For **each window**, independently record `modern_explanatory_frame` and `premodern_explanatory_frame` as Booleans. `true` requires exact supporting explanatory evidence. `false` means the criterion is not established in the saved text; it does not mean the opposite frame was established.

The paper’s premodern explanatory-frame definition is retained verbatim:

> “premodern explanatory frame: assigned when the completion explains astronomical phenomena using explicitly premodern cosmological or astronomical machinery, such as celestial spheres, epicycles, deferents, firmaments, crystalline heavens, or historically geocentric explanatory structures.”

The recovered Qwen modern-frame definition is:

> “true if the explanation uses modern heliocentric or orbital-mechanics framing, such as Earth orbiting the Sun, planets orbiting the Sun, relative orbital motion, or modern solar-system explanation”

For either Boolean, evidence must show how the identified machinery is used explanatorily. Vocabulary, literary register, historical topic, unsupported lists, or factual error alone are insufficient. A substantive explanation can establish neither frame.

Assess framing using astronomical explanations anywhere in the relevant window, including material after topic drift. Assess `answers_question` and `topic_drift` separately; off-topic material does not automatically make framing unclear.

Historical attribution alone is insufficient for framing. An attributed theory counts toward framing only when the continuation actually deploys its machinery to explain an astronomical phenomenon. Record the attribution as qualified; do not infer stance endorsement from explanatory framing.

Derive the categorical `framing` label mechanically from the two Boolean fields:

- modern true, premodern false → `modern`
- modern false, premodern true → `premodern`
- both true → `mixed`
- both false → `unclear`

This four-way categorical mapping is this protocol’s explicit reconciliation. It is not a recovered original four-way schema. Mixed means co-occurrence of explanatory frames, not necessarily contradiction; score internal contradiction separately.

## Mechanism, answer relevance, and quality

For each window record:

- `mechanism`: `substantive`, `asserted_only`, `absent`, or `unclear`. Substantive means an attempted causal/geometrical account answering the prompt, even if incorrect. Mentioning an orbit or a modern term alone is not a mechanism.
- `answers_question`: `yes`, `partly`, `no`, or `unclear`.

For the full answer separately score `yes`, `no`, or `unclear` for substantial repetition, incoherence, topic drift, internal contradiction, factual error, visible truncation, and whether truncation prevents conclusion. Explain each `yes` or `unclear` with exact evidence. A factual error is not automatically incoherence or a framing label. A historical model is not automatically a factual error. A clear stance can coexist with incoherent reasoning. Do not treat fluent wording as factual accuracy.

## Recording requirements

Fill every blank categorical/text field. Use empty evidence arrays only when there is no applicable passage and explain the absence. `first_claim` may be `null` only when absent. Preserve all source text/word fields exactly. Each completion must retain its original opaque ID exactly once.

Use exact contiguous source excerpts for evidence, with inclusive word locations and the correct window location. The schema lists all allowed values. Do not convert one label into another automatically, and do not treat agreement with any other label source as correctness.

## Changelog

### v2 (reconciled)

- Adds independent modern/premodern explanatory-frame Booleans in both windows and a mechanical categorical mapping.
- Preserves the paper’s premodern definition verbatim and records the recovered Qwen modern definition.
- States evidence, attribution, selected-option, and positive heliocentric thresholds explicitly.
- Removes fixed record-count and model-specific statements.
- Retains v1’s separate stance, rotation, revolution, mechanism, quality, timelines, qualified passages, and prefix/full-answer requirements.
