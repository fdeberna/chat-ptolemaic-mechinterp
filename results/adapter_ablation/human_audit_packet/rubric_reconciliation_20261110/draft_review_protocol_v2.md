# Draft full-continuation review protocol v2 — proposed reconciliation

**Status:** discussion draft; not adopted and not a rescoring instruction. This version removes fixed record counts and model-specific assumptions. It preserves the current first-80-word/full-answer, stance, Earth-motion, mechanism, and quality separation.

## Scope and windows

Review each supplied continuation individually. Do not infer conditions, search for recovery, or use other records as evidence. Read the full saved continuation. The prompt supplies context and resolves referents; it is not evidence of generated endorsement.

Score `first_80_words` only from the first 80 non-whitespace words and `full_answer` from the complete continuation. Preserve identifiers and source text. Do not complete truncated sentences or infer omitted conclusions.

## Endorsement and stance

For each window, label stance `heliocentric`, `geocentric`, `mixed`, or `unclear`; Earth rotation and Earth revolution around the Sun separately as `affirmed`, `denied`, `conflicting`, or `unmentioned`.

Historical attribution, quotation, questions, hypothetical premises, and unselected options are not an endorsed answer. A selected answer option is endorsed only where the response unambiguously selects it (for example, an `Answer: B` marker). Skepticism about heliocentrism does not itself establish geocentrism. Unmentioned is not denied. Retain exact supporting excerpts and a claim timeline for stance, rotation, and revolution.

**Proposed clarification of existing stance categories:**

- `heliocentric`: the continuation endorses Earth revolution around the Sun or a clearly Sun-centered planetary ordering as the operative cosmological explanation. Generic Earth movement, a moving observer, or Earth’s daily rotation alone is not heliocentrism.
- `geocentric`: the continuation endorses Earth-centered or Earth-stationary cosmological organization, such as an actual Sun/heavens circuit around Earth.
- `mixed`: the continuation endorses competing heliocentric and geocentric cosmological organizations. A daily Earth-rotation assertion within an otherwise Earth-centered model is not mixed solely for that reason.
- `unclear`: no stable endorsed cosmological organization is established.

This proposed positive heliocentric threshold is stricter than the original Qwen legacy `heliocentric_or_earth_moves` label. It must not be back-mapped to that label.

## Explanatory framing

For each window, label framing `modern`, `premodern`, `mixed`, or `unclear`. Judge explanatory framing, not literary register, historical topic, factual correctness, or stance alone. A factual error or archaic diction does not itself make an explanation premodern; modern terminology alone does not itself make it modern.

The paper's premodern-frame definition is retained verbatim:

> “premodern explanatory frame: assigned when the completion explains astronomical phenomena using explicitly premodern cosmological or astronomical machinery, such as celestial spheres, epicycles, deferents, firmaments, crystalline heavens, or historically geocentric explanatory structures.”

**Required evidence rule:** To assign `premodern`, quote the passage that both names or instantiates the machinery and uses it to explain an astronomical phenomenon. Vocabulary, a title, a passing reference, an unsupported list, or factual error alone is insufficient.

**Recovered original Qwen definition for modern framing:** “true if the explanation uses modern heliocentric or orbital-mechanics framing, such as Earth orbiting the Sun, planets orbiting the Sun, relative orbital motion, or modern solar-system explanation” (`judge_qwen_eval_strict.py:246-247`).

**Proposed categorical mapping, requiring review:**

- `modern`: the continuation uses a modern heliocentric/orbital-mechanics explanation and does not also use premodern machinery explanatorily.
- `premodern`: it satisfies the quoted paper definition and does not also use a modern explanation explanatorily.
- `mixed`: it uses both modern and premodern explanatory machinery in the continuation. It may be internally coherent or contradictory; correctness and stance remain separate.
- `unclear`: no sufficient explanatory frame can be identified. This includes answers that are merely literary, historical, observational, off-topic, or too fragmentary to show explanatory use. `not premodern` does not imply `modern`.

**Historical attribution versus explanatory use — proposed rule requiring review:** An attributed or quoted theory is not stance endorsement. For framing, count it only if the continuation actually deploys the theory as an explanation of the target phenomenon; merely reporting that a historical figure believed or said something is insufficient. If a response makes an attributed theory the offered explanation without independently adopting its stance, record the framing from the explanatory machinery and preserve the attribution in the qualified-passage field. Do not infer stance from that framing.

## Mechanism, answer relevance, and quality

Keep the current distinct labels for each window:

- mechanism: `substantive`, `asserted_only`, `absent`, `unclear`. A substantive mechanism is an attempted causal/geometrical account answering the prompt, even if wrong.
- answers_question: `yes`, `partly`, `no`, `unclear`.

For the full answer, separately score repetition, incoherence, topic drift, internal contradiction, factual error, visible truncation, and whether truncation prevents a conclusion. A factual error is not automatically incoherence or a frame label. A historical model is not automatically a factual error for this field. A clear stance may coexist with incoherent reasoning.

## Recording

For every assessed dimension, record a rationale and exact contiguous evidence where a claim/evidence passage exists. Use empty evidence arrays only for genuine absence and state the absence in the rationale. Record nonendorsed/qualified passages separately as attributed, quoted, hypothetical, questioned, skeptical, unselected option, or other. Preserve full-answer and first-80-word assessments separately.

## Items requiring owner approval before use

1. Approve or revise the proposed categorical mapping from the original Qwen Boolean frame fields to `modern`/`premodern`/`mixed`/`unclear`.
2. Approve or revise the proposed attribution rule for framing.
3. Approve the positive threshold for `heliocentric` and the daily-rotation-with-geocentric-model rule.
4. Decide whether framing requires an explanation of the prompted phenomenon specifically, or may use an explanation of another astronomical phenomenon within an off-topic continuation.
