# Stage 7A.5a | Blinded packet preparation

**Ready for primary release review. No annotation is authorized or complete.** The 480 primary records and 48 repeat assignments are blank. All 44 packets passed verification. The repeat set is held privately.

## Production integrity

The approved production lock `2a9440f1d115f22da29cd0c2ebe99931e238e3cd0f7e93b056cf2e0d3f4a0598` matched. All seven completion references, the frozen source and execution plans, runtime and prior proof digests, all 480 file hashes and all 480 embedded checksums reconciled. The manifest matched in exact order. Every one of 16 conditions has all 30 matched keys, two seeds per prompt and condition, in one generation session. No missing, duplicate, unplanned, technical or historical records were found. See [integrity verification](integrity_verification.json).

## Allocation and blinding

| Set | Packets | Assignments | Distinct prompts / conditions in each | Records per condition |
|---|---:|---:|---:|---:|
| Primary | 40 | 480 | 12 / 12 | 30 |
| Held repeat | 4 | 48 | 12 / 12 | 3 |

The primary mapping is one-to-one. The audit is exactly the frozen subset, with nine retrograde, ten daily, ten annual, nine Mercury/Venus and ten brightness records. The primary set contains 96 per stratum. No content or answer lengths entered selection. The existing allocation and order were used directly. All 528 public IDs are independent random 128-bit values with no collisions. The repeated texts have fresh IDs. Text itself can still be recognizable, making reviewer isolation important.

Each packet contains a single blank JSONL and its manifest, rubric, schema, session instructions and two structural utilities. Field-by-field template equality excluded extraneous metadata. Source prompts, full continuations, exact first-80-word boundaries and counts were verified for every assignment. Public IDs do not encode the packet, original ID, pairing or condition. The parent packet numbers are for organizer use only. See [packet checks](packet_validation.json).

## Protocol and workflow

The [protocol](annotation_protocol.md) and [schema](annotation_schema.json) are byte-identical to the files used for the full Stage 6B dataset. The same five support-file hashes were verified across all 20 Stage 6 production and eight historical packets. No rubric changes were made. The [reusable assignment prompt](reusable_annotation_prompt.md) directs individual reading and forbids automated semantic judgments.

Infrastructure changes are confined to read-only reconciliation with the Stage 7A.4 completion, separate primary and held storage, and a primary-only organizer. Every isolated workspace uses batch_01.jsonl so the frozen verifier need not be changed for 40 assignments. The organizer copies the seven files directly instead of extracting a ZIP. It preserves the established two-stage structural validation and rechecks completed returns on resume. [Synthetic test report](test_report.md) · [Organizer commands](execution_commands.md) · [Hashes and paths](provenance.json).

Do not share this directory. public_primary/ is the source bank, not a reviewer workspace. private/linkage.json, private/allocation.json and private/audit_hold/ stay with the organizer. No audit staging path is exposed by the helper. Individual fresh workspaces require an external access boundary. Copying files into a separate folder under a shared account alone does not enforce filesystem isolation.

## Workload and next decision

Plan 40 fresh sessions for the primary pass. At an illustrative five minutes per answer this is 40 reviewer-hours, plus four hours for the held audit if later approved. Actual credit usage depends on model, effort, answer length and corrections. Keep the previously successful low-effort configuration if approved. Review one packet at a time, use local structural checks and targeted corrections, collect immediately, and resume from the verified tracker. Avoid re-reading full campaigns or re-annotating valid batches.

The only pending primary release decision is explicit investigator authorization for Stage 7A.5b. Before assignment, confirm isolation is available and bind the authorization to the preparation provenance. No assignments were issued and no semantic analysis, inference or outcome summaries were performed.
