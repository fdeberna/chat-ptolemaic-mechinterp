# Stage 6A closeout | 2026-12-17

[Statistical analysis plan v1](analysis_plan.md) is frozen pending investigator approval. No Stage 6B implementation or unblinding is authorized by this document.

All paths below are relative to ../stage5b_v2_1_closeout_20261216/.

* Stage 5B report.md documents the primary consolidation. Preserve all 336 v2.1 assessments without correction or filtering.
* Under reliability_audit/release/, STAGE5C_A_RELEASE_REPORT.md documents release only. Completion is recorded in progress.json and returned/batch_01 through batch_04/organizer_validation.json (one per batch). All four tracker entries say RETURNED_STRUCTURALLY_VALID. No separate Stage 5C completion narrative was located.
* reliability_audit/stage5d/human_return/backup_1-48.jsonl is the original human return. reliability_audit/stage5e/report.md documents human validation and the completed independent AI comparison. Preserve both review streams unchanged. Agreement concerns reproducibility and does not establish ground truth.

The investigator reported that retrospective inspection suggested many human–AI disagreements arose from individual human annotation mistakes and a more permissive human application of the rubric. The investigator generally found the AI rationales defensible. This qualitative impression was formed after seeing disagreements. It is not independent adjudication and supports neither label changes nor corrected human agreement. Neither reviewer is established as ground truth.

The plan targets paired full-answer framing on the observed panel. It separates retention, contextual contribution and probability-scale interaction. Prompt resampling is exploratory. Relevance restrictions can introduce selection bias. Candidate regions require independent confirmation.

**Exposure exception.** A topic metadata search returned embedded historical condition summaries from scripts/report_contextual_ablation_review.py, including framing and content comparisons. This limits historical blinding, particularly for reused outputs. No Stage 5B annotation-to-condition linkage or inspection of condition-level v2.1 distributions occurred. No scientific results were calculated, inference run, labels changed, additional reviews launched, preservation checks repeated or commits made.

**Pending decisions.** Investigator approval is required before proceeding, including acceptance of the exposure limitation and discovery conventions. Exact compatibility of existing probe series remains to be checked after behavioral rankings are locked. No unsupported proxy will be substituted.
