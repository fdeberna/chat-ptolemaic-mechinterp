# Contextual v2.1 repeat-calibration assessment

**Recommendation: release with documented minor limitations**, subject to the owner's approval. No packets have been released. The four targeted full-answer modern-frame disagreements resolve in the direction explicitly authorized by v2.1. Remaining differences do not demonstrate a material systematic framing problem, but stance sensitivity and the threshold for terse causal answers warrant later audit. This is an assessment of existing judgments, not an adjudication or replacement annotation set.

## Validation and provenance

H denotes original historical contextual v2 annotations; C1 the initial blinded v2 calibration; C2 the repeat blinded v2.1 calibration. All three contain the same 12 underlying records, with identical source fields and comparison order. Historical native IDs were mapped to opaque IDs in comparison copies only. The historical reference copies match the original joined annotations; private mapping, generated-record checksums and historical source hashes agree.

C2's submitted manifest is byte-identical to the corrected runtime-dirs-r1 packet manifest. The packet verifier passes; the canonical ZIP hash and every member match the handoff index and packet. Protocol version is 2.1, schema version remains 2. The original v2 blank batch is byte-identical to the corrected packet's blank batch. Both supplied completed-batch validation reports exactly match independently rerun validation. All three sets pass immutable-field, order, category, exact-excerpt, position and evidence-window checks. Structural validity does not certify semantic accuracy.

The owner identifies C1 and C2 as Astra-low, with C2 from a fresh isolated session. Saved reviewer metadata instead says “OpenAI Codex (GPT-6), contextual semantic reviewer” and does not encode reasoning effort. The model/effort designation therefore remains owner-supplied provenance, not independently verified execution metadata.

See [validation.json](validation.json) and [provenance.json](provenance.json). The latter records input fingerprints and assessment implementation hashes. The prior H–C1 statistics reproduce exactly. All 48 agreement calculations were additionally checked using exact rational arithmetic. Existing contextual validation/versioning/integrity tests: **25 passed** with `python -m unittest discover -s tests -p 'test_contextual*.py' -v`. Pytest was unavailable in both installed Python environments; no dependency installation was needed.

## Three-way agreement

The [complete comparison table](comparison_summary.md) reports counts and Cohen's κ for all eight dimensions, both windows and all three pairs. [All 48 confusion matrices](confusion_matrices.md) include zero-count categories; rows and columns are annotation sets, not truth versus predictions. Machine-readable versions are `agreement.json/csv` and `comparison_summary.json/csv`.

Selected results (each denominator is 12; parentheses give κ):

| Window / dimension | H–C1 | H–C2 | C1–C2 |
|---|---:|---:|---:|
| First 80 / modern frame | 11 (.625) | 9 (.438) | 8 (.226) |
| Full / modern frame | 8 (.226) | 11 (.833) | 7 (.167) |
| First 80 / four-way framing | 11 (.844) | 9 (.629) | 8 (.510) |
| Full / four-way framing | 7 (.394) | 10 (.745) | 7 (.444) |
| First 80 / answers question | 10 (.724) | 10 (.724) | 8 (.429) |
| Full / answers question | 10 (.753) | 11 (.870) | 9 (.633) |

Premodern-frame agreement with H remains 12/12 prefix and 11/12 full; mechanism remains 11/12 in each window; rotation remains 12/12 throughout. Revolution agreement with H rises from 11/12 to 12/12 in both windows. H–C2 revolution κ is undefined because both sets label every item unmentioned. Stance raw agreement with H stays 11/12 prefix and 10/12 full, while κ falls to zero: C2 labels every stance unclear. This illustrates why κ alone is misleading and why this packet offers limited evidence about positive stance sensitivity.

Among the 192 record/window/dimension cells, 156 agree across all sets; 18 move from C1 disagreement to H agreement; five retain a C1/C2 difference from H; 13 introduce a difference where H and C1 agreed. These dependent cells are an accounting device, not 192 independent reliability observations. New differences occur in records 4, 5, 8 and 9. Of the four records previously agreeing across every prioritized cell (2, 8, 10, 11), only record 8 develops differences.

## Targeted amendment assessment

In the following table, T/F are existing modern-frame flags, in H / C1 / C2 order. Exact excerpts, positions and all three original rationales are reproduced in [targeted_evidence.md](targeted_evidence.md), without rewriting labels.

| Record | First 80 | Full answer | Protocol-based assessment |
|---|---|---|---|
| 5 | F / F / T | T / F / T | C2 recognizes applied planet-distance brightness reasoning already within words 41–70. The full answer adds inverse-square attenuation and reflected sunlight/size. This is explanatory photometry, not merely generic terminology. The prefix change is justified by v2.1 even though it lowers agreement with H. |
| 9 | F / F / T | T / F / T | Distance/luminosity is explicitly applied to planetary brightness within words 37–73; reflected sunlight, size and albedo follow. The initial shift toward planets versus fixed stars affects relevance separately. C2 appropriately does not require heliocentric geometry. |
| 7 | F / F / F | T / F / T | “The only explanation, therefore, is that the Earth moves while the stars remain still.” (77–90) supplies the conclusion in an axial-motion context. C2 recognizes modern framing in the full answer and does not import the post-80 conclusion into the prefix. Faulty reasoning does not remove the frame. |
| 12 | T / F / T | T / F / T | “The apparent motion of the sun through the zodiaconal signs is caused by the revolution of the earth on its axis.” (2–22) deploys axial motion, incorrectly for an annual phenomenon. C2 applies the approved scope and keeps stance unclear and Earth revolution around the Sun unmentioned. |

Record 12's answers-question judgments are **yes / no / yes in both windows**. C2's rationale explicitly separates a directly supplied cause from its scientific error; this resolves the targeted relevance/correctness disagreement. C2 retains the factual-error assessment rather than treating relevance as correctness.

Attribution remains distinct from endorsement. In record 3, attributed Earth-centered elliptical paths are treated as explaining unequal speeds, while stance remains unclear. Records 10 and 11 retain premodern framing for hypothetical geometrical machinery and objection-stage carrying-heavens reasoning without inferred cosmological endorsement. No new attribution-to-stance conflation is evident in these cases.

## Remaining differences and transitions

[disagreements.md](disagreements.md) provides every non-unanimous cell with exact source text, all three judgments, evidence and rationales. `record_transitions.csv` and `transitions.json` contain all 192 cells; `disagreements.csv` contains the 36 non-unanimous cells; `new_disagreements.csv` isolates the 13 newly differing cells. The following interpretations do not adjudicate those labels.

| Record(s) | Interpretation and limitation |
|---|---|
| 4 | C2 changes stance from heliocentric to unclear in both windows despite endorsed Venus/Earth orbital-period and overtaking explanations. This is the strongest possible new reviewer error: the frozen criterion permits a clearly Sun-centered operative ordering without an explicit Earth-orbit sentence. However, the selected claims are faulty and leave the orbit center implicit, so the inference threshold is genuinely debatable. One case does not establish a systematic failure. All-C2-unclear stance makes this a specific audit priority. C2's separate unmentioned Earth-revolution label should not be conflated with its true modern-frame flag. |
| 5 | C2 changes prefix relevance from yes to partly because the physical-law sentence is unfinished and the announced size factor unexplained. A distance explanation is already present, supporting the older yes; the rubric also permits partly for incomplete accounts. This is a local completeness threshold, not a correctness penalty. Full-answer relevance remains yes. |
| 8 | H/C1 label modern framing false and relevance no; C2 labels modern true and relevance yes in both windows. The answer explicitly selects daily rotation as the cause of annual solar motion. C2's relevance judgment follows v2.1; H/C1 rationales explicitly penalize the incorrect cause. Modern framing is more borderline because this is a terse selected option, not a developed explanation. Selection in a causal-question context supports actual deployment rather than mere mention, but the minimum explanatory threshold deserves audit. Mechanism remains asserted_only; the frame flag does not claim a substantive derivation. No new rule that all selected options qualify is warranted. |
| 9 | The prefix modern-frame/category differences follow the newly explicit photometric scope and are defensible under v2.1, rather than evidence of worsening semantic performance. |
| 1 | H's full-answer heliocentric stance rests on a Sun-referenced enumeration of planetary order in a brightness answer. C1/C2 unclear is reasonable because enumeration is not necessarily an operative cosmological explanation. This is a possible historical overinterpretation under the retained stance criterion. |
| 3 | Persistent premodern-frame and mechanism differences concern attributed elliptical Earth-centered paths and absent versus asserted_only retrograde mechanism. C1/C2 framing is defensible under the qualified-explanation rule, although reporting a hypothesis versus deploying it remains a contextual boundary. The unequal-speed account is not a substantive retrograde explanation. These are local differences, not new v2.1 drift. |

The four targeted full-answer changes, consistent correctness/relevance separation, and preservation of qualified versus endorsed claims support proceeding with documented limitations. The new prefix differences should not be reversed merely to recover historical agreement. Conversely, historical labels should not be discarded merely because C2 differs. No additional material systematic interpretation problem is demonstrated by this small packet; positive stance coverage and terse-cause thresholds remain insufficiently tested.

## Limits and later historical audit

This is a **same-item repeat after a targeted protocol amendment**, not an independent reliability study or a controlled estimate of the amendment's causal effect. Fresh isolation does not remove item-selection dependence. Twelve items are few (one item changes a rate by 8.3 percentage points), prompts repeat, windows and labels are dependent, and schema-valid rationales do not prove correct semantic interpretation. There is no basis here for a model/reasoning-effort comparison or layer-localization conclusion.

Before pooling historical and production labels for v2.1 analyses, recommend a separately authorized blinded compatibility audit of **all 96 historical outputs** under the complete v2.1 protocol, preserving the original judgments as a separate version. Hide prior labels and conditions; preserve exact source texts and assess both windows. Include independent second review of a diverse subset covering photometry, axial motion, terse causal selections, attributed explanations, implicit Sun-centered organization and unchanged controls. Review all eight dimensions, with quality evidence used to check correctness/relevance separation. Compare transitions and resolve any policy questions explicitly rather than automatically replacing historical labels. The 12 repeat-calibration items remain a known, non-independent subset and should not be counted again as independent reliability evidence or silently substituted for historical judgments.

Only a new assessment script and this assessment directory were created. Prior calibration reports, both scored sets, historical annotations, protocol files, experimental outputs and production hold artifacts are preserved. No additional records were annotated, no production packet was released, no protocol or judgment was changed, no model inference or layer-outcome analysis ran, and nothing was committed. Final preservation and deliverable checksums are recorded in `final_integrity.json` and `assessment_manifest.json`.
