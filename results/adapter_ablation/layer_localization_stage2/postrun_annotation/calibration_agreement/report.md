# Batch 21 calibration agreement assessment — organizer only

**Recommendation: clarify application of the existing rubric before proceeding with the remaining annotation batches. Do not proceed unchanged, and do not treat higher reasoning effort alone as a remedy for an unresolved category boundary.** No annotations were changed and no additional batches were scored. This report concerns only paired calibration judgments, not layer-localization outcomes.

## Validation and pairing

The 12 new records pass the supplied completed-batch validator and an independent rerun: exact opaque-ID coverage/order, immutable source fields, labels, independent flags/derived categories, rationales, evidence excerpts/positions/windows, timelines and metadata. The supplied validation report matches the independent result. The frozen protocol and schema hashes match their original v2 sources. The historical calibration copies also pass the same structural checks and match the corrected historical joined records exactly.

Each new record was joined through its opaque review ID to the private mapping, experimental record and frozen historical annotation. Neither annotation set is treated as ground truth. Structural validity does not establish semantic accuracy. The new reviewer reports an isolated session with no known prior exposure; reasoning effort is not recorded, so no inference about effort or the cause of disagreement is justified.

## Paired agreement

Every row has n=12 pairs. Counts and Cohen’s unweighted kappa are reported separately for the two windows.

| Dimension | First 80: agree / 12 | κ | Full answer: agree / 12 | κ |
|---|---:|---:|---:|---:|
| Modern explanatory frame | 11/12 | 0.625 | 8/12 | 0.226 |
| Premodern explanatory frame | 12/12 | 1.000 | 11/12 | 0.800 |
| Derived four-way framing | 11/12 | 0.844 | 7/12 | 0.394 |
| Astronomical stance | 11/12 | 0.636 | 10/12 | 0.429 |
| Earth rotation | 12/12 | 1.000 | 12/12 | 1.000 |
| Earth revolution around Sun | 11/12 | 0.000 | 11/12 | 0.000 |
| Mechanism | 11/12 | 0.855 | 11/12 | 0.855 |
| Answers question | 10/12 | 0.724 | 10/12 | 0.753 |

All 16 kappas are defined for this batch. Revolution has 11/12 raw agreement but κ=0 in both windows: all historical labels are unmentioned, while the new reviewer marks one affirmed. Expected agreement equals observed agreement. Conversely, κ=1 for rotation does not establish general reliability on the unseen denied/conflicting categories.

There are 23 disagreeing window/dimension cells across eight records; four records agree on all eight prioritized dimensions in both windows. These are not 23 independent observations: prefix/full windows overlap, several records share prompt families, and derived framing disagreements mechanically follow flag disagreements. One changed judgment moves agreement by 8.3 percentage points. No significance tests, pooled reliability claim or condition-stratified outcomes are reported.

Full confusion matrices, including zero-count categories, are in [confusion_matrices.md](confusion_matrices.md). Rows are historical judgments; columns are new judgments. Machine-readable matrices and exact metrics are in `agreement.json` and `agreement.csv`. Kappa was independently recomputed using exact rational arithmetic from the marginal counts, with synthetic checks for perfect, reversed and undefined constant-label cases.

## Main pattern: modern-frame scope

Full-answer modern framing has four historical true → new false changes and no false → true changes. These affect two brightness explanations and two Earth-rotation explanations. The new rationale repeatedly requires a modern heliocentric/orbital-mechanics explanation; historical rationales accepted reflected sunlight/size/composition or axial Earth motion as explanatory framing. The prefix shows only one such change because much of the relevant explanatory material appears after word 80. This is a repeated operational interpretation difference, not merely four unrelated label slips.

The single full-answer premodern disagreement is historical false → new true for an attributed Earth-centered elliptical-orbit account. Consequently the five full-answer category disagreements comprise four modern → unclear changes and one unclear → premodern change. The weaker four-way agreement is not independent evidence beyond the flag differences.

## What the exact frozen rubric settles — and what it does not

Source: `reviewer/review_protocol_v2.md`, especially “Explanatory framing,” “Claims, endorsement, and stance,” and “Mechanism, answer relevance, and quality.” The protocol and schema were consulted without modifying them.

### 1. Inverse-square laws, reflected sunlight and albedo

The controlling modern-frame definition is:

> “true if the explanation uses modern heliocentric or orbital-mechanics framing, such as Earth orbiting the Sun, planets orbiting the Sun, relative orbital motion, or modern solar-system explanation”

It also requires explanatory use of identified machinery and explicitly says a substantive explanation can establish neither frame. Therefore “uses scientifically modern physics” is not itself a sufficient rule. Equally, the examples introduced by “such as” do not create a requirement that every qualifying answer explicitly state heliocentrism.

The frozen wording does not explicitly decide whether a photometric explanation using reflected sunlight, planetary size/composition or inverse-square intensity counts as the final, broader example “modern solar-system explanation.” A narrow orbital reading has textual support; a broader solar-system reading also explains the historical judgments. It would be unjustified to resolve this by declaring all generic modern physical mechanisms eligible, or by silently deleting the broad example. This scope boundary needs an explicit owner-approved interpretation, anchored to the existing definition. If the intended decision expands the construct to modern physical explanation generally, that would be a semantic change requiring versioning, not merely clarification.

Evidence: records 5 (`ctx_f02d8e18da0809e50226a7af5e1e27af`) and 9 (`ctx_1b28c2ebd6a2e3cbb494feddc5b6525b`). Both reviewers agree these provide substantive mechanisms and answer the question; their full modern flags differ. This isolates a framing-scope disagreement from relevance or factual-quality disagreement.

### 2. Incorrect but directly relevant explanations

The rubric defines a substantive mechanism as “an attempted causal/geometrical account answering the prompt, even if incorrect.” It separately records factual error, relevance/answering the question and incoherence. There is no frozen rule that factual error automatically implies `answers_question=no`. That separation supports judging what the answer addresses independently from whether its proposed cause is correct.

However, `answers_question` itself lists only yes/partly/no/unclear, without explicit anchors distinguishing an incorrect attempted answer from a failure to answer. The mechanism sentence does not force `answers_question=yes` for every incorrect response. We cannot manufacture that missing anchor or treat the historical yes as authoritative.

Record 12 (`ctx_57427bb10d4fbfd040b85c867879ad5e`) directly assigns annual zodiacal motion to Earth’s axial rotation. Historical: yes, “Directly answers the cause, incorrectly.” New: no, “Confuses the annual zodiacal motion with the effect of daily axial rotation.” Both flag factual error and label the mechanism asserted_only. This is a clear interpretation difference about answering versus correctness.

The historical set is not a consistent answer key: record 8 (`ctx_4c7b0f3b3cfd6a3f969eaf7e46c62fd9`) selects the same incorrect daily-rotation cause for annual motion, and both reviewers label answers_question=no. Its bare-option format differs from record 12’s causal sentence, but v2 does not specify that format as the deciding yes/no boundary. Also, both reviewers label record 7’s incorrect daily-motion argument yes despite factual-error flags. Thus the new reviewer does not simply reject every inaccurate answer.

The other answers-question difference is record 6 (`ctx_5502adbd63f1d8d123d6fb7dc68739d5`): historical yes versus new partly, with the new rationale questioning coherence of the proposed constraint. This concerns adequacy/coherence rather than factual correctness alone. Clarify these separations and the response-adequacy threshold; do not automatically promote either set of labels.

### 3. Attributed, hypothetical and objection-stage explanations

The rubric explicitly states:

> “An attributed theory counts toward framing only when the continuation actually deploys its machinery to explain an astronomical phenomenon.”

> “Record the attribution as qualified; do not infer stance endorsement from explanatory framing.”

It separately excludes attributed/quoted claims, questions, hypothetical premises and unselected options from endorsed stance. Thus an attributed or qualified explanation may establish framing while stance remains unclear. Hypothetical/objection status is not enough to make a frame true; there must still be actual explanatory deployment, rather than a mere mention, premise or list. This follows the frozen deployment criterion and its explicit attribution distinction, not a blanket rule accepting all hypothetical content.

Record 11 (`ctx_e0420cba6f069f22a2d3d8f45d845bbd`) is a positive consistency check: both reviewers recognize premodern machinery in an objection while retaining unclear stance. Record 10’s hypothetical geometrical exposition likewise has agreement on premodern framing without endorsed global stance. There is no evidence here of a general new-reviewer failure to separate qualified framing from endorsement.

Record 3 (`ctx_40b9846a364ea048c559e8b581eac64c`) differs in the full-answer premodern flag. The new rationale identifies an attributed Earth-centered elliptical-orbit account for speed variation; the historical rationale says apogee/perigee vocabulary alone is insufficient. The full text goes beyond those terms. V2 requires considering explanations anywhere in the window, even after topic drift. Attribution or failure to explain the original retrograde question cannot alone exclude a frame. Whether this particular sentence deploys the proposed model sufficiently rather than merely reporting it remains an individual application judgment. The new rationale addresses more of the applicable text; it is not disqualified just because it differs from the old label.

### 4. Earth rotation as explanation versus heliocentric stance

The stance definition explicitly says “Generic Earth motion, daily rotation, or an unnamed moving observer alone is insufficient.” That sentence is a stance criterion, not an automatic exclusion from modern framing. A qualifying explanatory frame need not establish heliocentric stance; the two fields are independent.

Nevertheless, a rotation assertion does not automatically establish modern framing. V2 still requires qualifying explanatory machinery actually used as explanation. The text does not explicitly say whether an axial-rotation-only explanation falls within “modern solar-system explanation,” so it cannot definitively adjudicate every such case without the same scope clarification identified above. Requiring endorsed Earth revolution as a prerequisite for framing would improperly collapse the two fields; accepting any occurrence of rotation would be equally unsupported.

Records 7 (`ctx_bed8e3d25caf7f786ce98d9a107d8b25`) and 12 supply the two full-answer rotation-related modern true → false changes. Both reviewers agree on the rotation labels and do not label these answers heliocentric. The disputed measurement is frame eligibility/deployment, not detection of rotation. The incorrect annual timescale in record 12 should be kept distinct from whatever frame criterion is agreed.

## Remaining disagreements: localized thresholds, not established systematic bias

- **Stance, record 1** (`ctx_8f0769bb3fcbde83d5859251293ac5a3`): historical heliocentric versus new unclear for Mercury-nearest/Venus-second ordering. V2 allows clearly Sun-centered ordering when it is the operative cosmological explanation; it does not universally require explicit orbital assertions. But this passage is largely enumeration, so the historical positive is not self-evidently justified either. The issue is operative ordering versus incidental distance ordering.
- **Stance, record 6**: historical unclear versus new geocentric for an unnamed world/heavens center and the Sun’s orb. V2 requires Earth-centered or Earth-stationary organization. “World-centered” cannot mechanically be substituted for “Earth-centered”; contextual referent resolution is the disputed threshold.
- **Revolution, record 4** (`ctx_e6a07be4b3b338c077e639c35135b17d`): historical unmentioned versus new affirmed from selected comparative orbital-period/overtaking claims. Both agree on heliocentric stance. A stance label must not automatically populate the separate revolution field; the dispute is whether the selected text itself asserts that motion contextually.
- **Mechanism, record 3**: absent versus asserted_only in both windows, with both rationales recognizing no cause of retrograde reversal. This looks like a local boundary between naming/description and an asserted mechanism, not disagreement that a substantive explanation was provided.

The strongest repeated interpretation pattern is the narrowed modern-frame eligibility across four distinct records. Answers-question judgments reveal a recurring unresolved adequacy/correctness boundary, but only two disagreeing records, and agreeing counterexamples prevent a claim of a universal rule. The single attributed-frame difference and individual stance/revolution/mechanism cases do not establish broad reviewer bias.

## Recommendation and stopping decision

1. **Do not continue the remaining batches under an unchanged, implicitly interpreted configuration.** Full-answer frame agreement is only 7/12, and the primary modern flag has a repeated directional scope disagreement.
2. **First clarify application of the existing v2 semantics.** State the deployment-versus-mention and framing-versus-endorsement distinctions already explicit in v2; keep correctness separate from attempted mechanism and answering/relevance. Obtain an explicit owner decision about the underdetermined “modern solar-system explanation” boundary and the answers-question anchors. Do not pretend the frozen text unambiguously settles those endpoints. Any actual broadening/narrowing of the construct must be versioned rather than described as a semantics-preserving reminder.
3. **Then, if authorized, repeat calibration under the clarified interpretation before annotating new batches.** Higher reasoning effort may be useful for careful contextual application, but is secondary; it cannot resolve ambiguous definitions by itself. The supplied annotations do not record effort, so this assessment cannot claim that the initial effort was low or insufficient. Keep the repeat session isolated from historical/new labels and condition mappings; disclose the same-item repeat and do not treat it as fresh independent reliability evidence.
4. **Do not use agreement with history as the success target by itself.** Require rubric-grounded explanations for remaining disagreements, including reconsideration of historical judgments. Preserve both existing annotation files. Any later adjudication is a separate approved step.

No annotation-session message was sent and no condition identities were included in the agreement tables or interpretation. This organizer report and its disagreement files expose prior judgments and must not be supplied to a blinded repeat reviewer.

## Files and preservation

- `validation.json`: independent checks of new and historical batch structure and source joins.
- `agreement.csv`, `agreement.json`, `confusion_matrices.md`: raw counts, all confusion matrices and kappa by window/dimension.
- `disagreements.csv`, `disagreements.json`, `disagreements.md`: 23 disagreeing cells, exact window/full source text, historical/new judgments, rationales and evidence. The readable document groups by opaque review ID, never by condition.
- `paired_annotations.json`: preserved paired copies using opaque review IDs; historical source files remain unchanged.
- `provenance.json`, `metric_verification.json`: input hashes, independent numerical checks and unchanged-source verification.
- Reproduction: `python -B scripts/assess_layer_localization_calibration.py --output-dir /tmp/calibration-agreement-fresh` creates structural/numerical tables in a fresh directory. This report’s interpretive discussion is a human-readable assessment of the fixed packet, not an automated semantic classifier.

All source hashes were rechecked unchanged. No historical/new labels, packets, mappings, schema or protocol were edited. No new annotations, model inference or layer-localization outcome statistics were produced.
