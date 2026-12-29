# Stage 7A.2 | Confirmation preparation

**CPU preparation complete. Protocol release pending.** No technical or production generation is authorized. The [protocol](final_protocol.md) and [analysis plan](analysis_plan.md) have a prospective content lock in [provenance](provenance.json). The [status record](protocol_status.json) keeps execution closed pending the separately documented decisions below.

## Design and review

The original 12 conditions expand to 16 by including E4, E7, L7 and L4. The eight A,C,B combinations now measure the contribution of 5–7 on four backgrounds. E7−E4 and L4−L7 repeat the discovery comparisons on the new panel. The four controls remain 2–4, 8–10, 16–18 and 24–26 in isolation and removal, with shared base and intact. The [condition table](conditions.csv) and [explicit masks](masks.json) give the exact membership. No base block is removed.

The plan reports magnitudes, deletion robustness, uncertainty, replication, context dependence, control advantages and selectivity separately. It includes the full saturated factorial expansion. The 10/5/10 pp margins are prospective practical choices. Primary full-answer modern framing remains separate from secondary premodern framing. Selective transitions retain all matched keys in the denominator. No historical judgments enter the estimates.

[Panel 7A.2-v1](final_prompt_panel.jsonl) contains three distinct stems in each of five topics. [Revision log](prompt_revision_log.csv) records exact old and new texts, inferred editorial rationale and UTF-8 text hashes. Only s7_01_01, s7_03_03, s7_04_03 and s7_05_03 changed. The Venus crescent item s7_05_02 and ten other texts are unchanged. Stable IDs and the logical seed filename survive the version change.

**Independent reviews documented: zero of two.** Investigator approval of edits does not resolve independent review. [Text screening notes](prompt_review_status.csv) are preliminary, with no reader decisions entered. No explicit modern or premodern explanatory machinery is required. All stems invite an explanation. I compared lowercased alphanumeric tokens using SequenceMatcher without autojunk against the 253 historical/demo texts, the other original drafts and the revised panel. No normalized duplicate beyond unchanged self-matches. Maximum historical similarity .476 concerned s7_05_03 versus inferior_planets_001_a, with a different question about brightness. Maximum within-panel similarity was .383. Lexical screening cannot establish conceptual novelty or exclude undocumented use.

Three issues warrant explicit review before accepting the panel.

- **s7_03_03** asks about the annual solar path. The direction and return are more specific, but the core question may restate questions_010 and astro_024. The previous protocol excludes conceptual restatements. This is the main eligibility concern.
- **s7_02_01** assumes the usual comparison of northern star trails. Taken globally, proximity to the opposite pole limits that generalization.
- **s7_04_03** uses the conventional shorthand “directly opposite”. Review whether literal angular precision distracts from the intended contrast and whether the question is sufficiently distinct from s7_04_02.

No further wording changes were made. The [independent review packet](review_packet/README.md) includes a shuffled worksheet and text-only comparison list. Give separate copies to independent readers without the design notes or outputs. Resolve issues before approving a study lock. If a revision is required, retain this version and rebuild the dependent files under a new lock.

## Effective adapter updates

The pinned adapter SHA256 matched. The CPU diagnostic checked all 392 factors for the 196 projections and used float64 rank-16 Gram matrices with scale 2. Sum squared norms across disjoint matrices, then take the square root. No base model or full effective update was loaded or constructed.

| Blocks | Frobenius norm |
|---|---:|
| 2–4 | 16.915 |
| **5–7** | **13.933** |
| 8–10 | 13.385 |
| 16–18 | 12.013 |
| 24–26 | 14.276 |

The candidate lies within the control range. Its nearest totals are 24–26 and 8–10. Equal block counts do not guarantee equal magnitude. Across the network the norm was 41.941, with MLP 40.413 and attention 11.218. The largest block norm was block 3 (12.799). A, C and B had norms 19.064, 13.933 and 34.662 across different numbers of blocks. No trustworthy base denominators were available. Relative norms are unavailable. These are parameter-space summaries only. No scaling, selection or behavioral normalization uses them.

[Depth figure](adapter_norms/depth.svg) · [Modules](adapter_norms/modules.csv) · [Blocks](adapter_norms/block.csv) · [Projections](adapter_norms/projection.csv) · [Components](adapter_norms/component.csv) · [Intervals](adapter_norms/intervals.csv) · [Factorial groups](adapter_norms/factorial.csv) · [Definitions](adapter_norms/definitions.json)

## Implementation and verification

The new files are repository-relative. All prior Stage 6 code and frozen results remain intact.

| Path | Role |
|---|---|
| scripts/run_stage7_confirmation.py | CPU-default entry point, approval and content locks, tokenization, process lock and resume |
| scripts/stage7_design.py | Panel, module and mask validation, deterministic seed and [generation plan](generation_plan.json) construction |
| scripts/stage7_runtime.py | Separate backend adapted from Stage 6 execute, reusing its record, hook and cache checks and the validated controller |
| scripts/stage7_analysis.py | Matched estimands, saturated algebra, transitions, bootstrap, deletions and grading helpers |
| scripts/stage7_packets.py | Fixed allocation, future private linkage and standalone v2.1 blank packet preparation |
| scripts/stage7_norms.py | Adapter-only diagnostic |
| tests/test_stage7_confirmation.py | CPU, mocked and synthetic tests |

New configuration resides here in final_prompt_panel.jsonl, masks.json, generation_plan.json, protocol_status.json, provenance.json and private/allocation.json. No global configuration edits. Both tokenizers agreed across all 480 inputs. All **16 focused tests passed**. See [test report](test_report.md) for the CPU commands and simulation limits.

The private schedule covers 480 unique records in 40 packets and 48 repeat assignments in four additional packets. Every packet has 12 distinct prompts and 12 distinct conditions. Each condition occurs 30 times in primary review and three times on distinct prompts in the audit. Audit topic counts are retrograde 9, daily 10, annual 10, Mercury/Venus 9 and brightness 10. No constraint relaxation was needed. Opaque public IDs and private linkage are created only from validated future records. No scored or production packets exist.

## Budget and release gates

[Budget](budget.csv) projects 480 × 7,990.92/238 seconds = **4.48 hours** under comparable Stage 6 sweep conditions. Reserve additional startup, technical validation and contingency time. The 528 reviews cost approximately 44 reviewer-hours at an illustrative five minutes each, excluding calibration, adjudication and repairs. The 150-token ceiling remains fixed despite historical truncation.

The content lock covers definitions, plans, code, tests, schema and local metadata. The mutable release status is separately snapshotted. Technical mode requires explicit Stage 7A.3 authorization and a matching investigator approval file. Production additionally requires final protocol approval, two distinct full-panel reviews, documented acceptance of every item, a matching technical pass and separate production authorization. These are local provenance checks, not independent authentication of the approver. Keep approval and linkage files under organizer control. The technical fixture is separate from the panel. No production record is reused from any other campaign.

**Stop here.** The next GPU step requires explicit approval. This stage performed no GPU work, model inference, technical generation, production annotation or new probe fitting.
