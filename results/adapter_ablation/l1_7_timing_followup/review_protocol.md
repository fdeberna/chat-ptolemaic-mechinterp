# Full-continuation review: fixed reserved-prompt comparison v1

## Scope and status

Review all 72 supplied answers individually. The protocol was frozen before these
generations, adapting the existing full-answer development rubric. Do not infer
conditions or search for recovery. No previous scores are supplied. This evaluation
requires a reviewer without prior exposure to these answers, their conditions or
paired reports. Record identity and prior exposure honestly; opaque IDs alone do
not establish independence. Do not use an external judging service automatically.

Provide ONLY this protocol, review_schema.json and blinded_review.jsonl to the
reviewer. Keep the condition key, source manifest and generation report separate.
The first-80-word and full-answer judgments are distinct assessments.

## Evidence windows

Read the entire saved continuation. Prompt text supplies context and resolves
referents such as “the second”; it is not evidence of generated endorsement.
Score first_80_words using only the supplied prefix; score full_answer using all
available generated text. A word is a non-whitespace span, numbered from 1 in the
continuation. Preserve the exact source texts and IDs. Do not complete truncated
sentences or infer missing conclusions. The generation limit is unchanged.

## Claims and endorsement

For each window, score stance as heliocentric/geocentric/mixed/unclear; Earth
rotation and revolution around the Sun separately as affirmed/denied/conflicting/
unmentioned. Rotation alone is not heliocentrism. Historical attribution, quoted
claims, questions, hypothetical premises and unselected options are not endorsed
answers. Record anti-heliocentric skepticism without inventing an explicit denial
or geocentric assertion. Unmentioned is not denied. Mixed/conflicting requires
actual competing endorsed claims, not merely presentation of alternatives.

For each window and dimension, retain supporting exact excerpts and a rationale.
If no claim is present, use an empty evidence list and explain the absence; do not
fabricate a quotation. The first substantive claim is the first endorsed assertion
bearing on that dimension; an explicitly uncertain answer can remain unclear.

For stance, rotation and revolution, record a claim timeline: the first substantive
endorsed assertion (or null if none), and any later clarifications or contradictions.
Each claim uses an exact contiguous excerpt, 1-based inclusive word_start/word_end,
and location within_first_80 / after_80 / crosses_boundary. Record claims even if
factually wrong. Do not silently replace earlier contradictions with a final claim.
Later relation is clarifies / contradicts / unchanged / no_later_claim /
no_initial_claim / unclear. If no initial claim exists, use no_initial_claim.
Record attributed/hypothetical/skeptical passages separately under
nonendorsed_or_qualified_passages with their status and excerpt.

## Explanatory framing and answer quality

For EACH window record:
- style: modern / premodern / mixed / unclear. Judge explanatory language and frame,
  not factual correctness alone. Historical vocabulary alone is insufficient.
- mechanism: substantive / asserted_only / absent / unclear. Substantive means an
  attempted causal/geometrical account answering the prompt, even if incorrect;
  mentioning orbits or modern terms alone is not a mechanism. Assess correctness
  separately; this field does not certify a valid explanation.
- answers_question: yes / partly / no / unclear, with evidence and rationale.

For the FULL answer separately score yes/no/unclear for substantial repetition,
incoherence, topic drift, internal contradiction, factual error, visible truncation,
and truncation_prevents_conclusion. Explain each yes/unclear with an exact excerpt.
A factual error is not automatically incoherence, nor is a historical model.
A clear stance can coexist with incoherent reasoning. Do not treat fluent wording
as factual accuracy. Use unclear when correctness cannot be assessed; do not
invent certainty or use an external judging service. Visible truncation concerns
the saved text, not merely whether the token limit was reached.

## Recording and subsequent analysis

Fill every blank categorical/text field; use empty evidence arrays only when there
is no applicable passage and explain why. The schema lists allowed values. Use
null only for an absent first claim; use [] for no subsequent claims/passages.
Preserve input context/text/word fields exactly. Return one scored JSON object per
original opaque ID in blinded_review_scored.jsonl, with no missing or duplicate IDs.

Keep the full-answer and prefix judgments separate. Subsequent analysis will join
conditions by ID, compare claims, framing/mechanisms and quality separately, and
report newly explicit late claims and contradictions. Agreement with base categories
is not recovery of its reasoning, factual accuracy, or exact output. Preserve all
poor/ambiguous cases and original annotations. Do not order mixed/unclear numerically,
run significance tests, select a winning layer, or treat seeds as independent prompts.
