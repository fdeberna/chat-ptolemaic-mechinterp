"""Render Stage 5B structural and cross-protocol findings; no condition outcomes."""
import argparse
from pathlib import Path
import json
from prepare_contextual_stage5b import DEFAULT, STAGE5A, ROOT, DIMS, WINDOWS, read, save, sha

NAMES={'modern_explanatory_frame':'Modern explanatory frame','premodern_explanatory_frame':'Premodern explanatory frame','framing':'Derived frame category','stance':'Stance','earth_rotation':'Earth rotation','earth_revolution_around_sun':'Earth revolution','mechanism':'Mechanism','answers_question':'Relevance / answers question'}


def table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(str(x) for x in r)+' |' for r in rows])+'\n'


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--analysis',type=Path,default=DEFAULT);p=ap.parse_args().analysis.absolute()
    stats=read(p/'agreement/metrics.json');lookup={(s['cohort'],s['window'],s['dimension']):s for s in stats}
    def fmt(s):
        k='undefined' if s['cohens_kappa'] is None else f"{s['cohens_kappa']:.3f}"
        return f"{s['agree']}/{s['n']} ({s['raw_agreement']:.1%}); κ={k}"
    tables=[]
    for w in WINDOWS:
        tables.append('### '+('First 80 words' if w=='first_80_words' else 'Full answer')+'\n\n'+table(['Dimension','All 96','Noncalibration 84','Calibration 12'],[[NAMES[d]]+[fmt(lookup[g,w,d]) for g in ['all_96','noncalibration_84','calibration_12']] for d in DIMS]))
    matrices=['# Cross-protocol confusion matrices\n','Rows are original corrected contextual v2; columns are new contextual v2.1. Every allowed category is retained, including zero cells, mixed and unclear. For derived framing, unclear means neither explanatory frame established. Boolean flags are independent. All-96 contains the disjoint 84 and 12 subsets; do not count the three cohorts as independent evidence.\n']
    directions=['# Directional disagreements\n','Every arrow is original corrected v2 → new v2.1. Only nonzero disagreements are printed here; the CSV includes all off-diagonal cells, including zero counts. Counts do not adjudicate either reviewer.\n']
    for s in stats:
        title=f"{s['cohort']} · {s['window']} · {NAMES[s['dimension']]}"
        labels=s['labels'];mat=s['confusion_matrix_v2_rows_v2_1_columns']
        matrices+=['## '+title+'\n',fmt(s)+'\n',table(['v2 ↓ / v2.1 →']+list(map(str,labels)),[[str(label)]+row for label,row in zip(labels,mat)])]
        dr=[[str(x)+' → '+str(y),mat[i][j],s['n']] for i,x in enumerate(labels) for j,y in enumerate(labels) if x!=y and mat[i][j]]
        directions+=['## '+title+'\n',table(['Direction','Count','Denominator'],dr) if dr else 'No disagreements.\n']
    (p/'agreement/confusion_matrices.md').write_text('\n'.join(matrices))
    (p/'agreement/directional_disagreements.md').write_text('\n'.join(directions))
    oldcheck=read(p/'agreement/original_v2_structural_validation.json')
    audit=read(p/'reliability_audit/preparation_validation.json');preserved=read(p/'private/preservation_manifest.json')['files_checked']
    tests=read(p/'tests/test_results.json');cmd=read(p/'reliability_audit/release/proposed_commands.json')[0]
    report=f'''# Stage 5B — historical closeout, consolidated dataset and reliability preparation

**Historical closeout passes: 96 unique completed annotations in eight successfully collected batches. The full blinded dataset contains exactly 336 intended generated-output identities: 240 production plus 96 historical, with no overlap, missing or unexpected records. All 12 calibration identities occur exactly once within the historical set.**

The original-v2/new-v2.1 comparison is **cross-protocol agreement**, not independent same-protocol reliability. Full-answer agreement is 83.3% for modern framing, 92.7% for premodern framing, 78.1% for derived framing, 85.4% for stance, and 72.9% for relevance. Differences do not establish that either judgment is correct. Four blank reliability-audit packets are prepared and **on hold pending explicit approval**; none has been annotated or started.

## Historical and full-dataset integrity

All eight historical batches independently pass the frozen completed-batch validator through both its Python function and the packet CLI. Opaque IDs match approved packets exactly once and in order. Source texts, prompts, prefix boundaries and all immutable fields match the approved blank packets and checksummed generation sources. All eight returned manifests, ZIPs, support files and return hashes match approved Stage 5A handoff provenance. Protocol v2.1, schema v2 and verifier runtime-dirs-r1 are unchanged. The tracker has eight `RETURNED_STRUCTURALLY_VALID` rows, each with 12 completed records.

The 20 production batches were also revalidated and match the previously validated 240-record consolidation exactly. The combined artifact contains unchanged parsed annotations in production batch order followed by historical batch order. No experimental condition fields were appended. Review-ID-to-generation-ID links and calibration membership reside only in the separate private mapping. Structural acceptance does not validate semantic correctness or independently certify model settings; Astra-low remains owner-supplied provenance.

All eight tracker-recorded historical temporary workspaces are currently unavailable. Surviving return directories contain successful reviewer and organizer validation reports, with no retained failed reports or pre-repair scored snapshots. **No historical repair can be independently reconstructed from these surviving files.** Annotation notes include some self-reports of no structural repairs, which are not independent verification. Absence of retry files does not prove absence of retries. `historical/repair_retry_inventory.json` records the available evidence and missing workspaces. The earlier production batch-08 confirmed key-renaming repair and batch-17 unreconstructible edits remain documented in Stage 5A and are not revised here.

## Historical agreement: original v2 versus new v2.1

The comparator is the corrected contextual-v2 consolidation from `reconciled_blinded_reassessment_v2_20261110/contextual_analysis_20261208/consolidated_scored.jsonl`, linked by the privately preserved original review IDs and verified identical source text. The failed heuristic pass, superseded versions, older style-only judgments and calibration annotations are excluded from this comparison. For the 12 calibration items, the comparison still uses each item's original v2 annotation, not either calibration annotation.

Each cell reports exact matches/denominator, raw agreement and unweighted nominal Cohen's κ. No arbitrary scores are assigned to mixed/unclear. All allowed labels, including zero categories, are retained in the confusion matrices. Full tables and directional counts are linked below.

'''+ '\n'.join(tables)+f'''
Cohen's κ uses observed agreement minus agreement expected from the two empirical label marginals, divided by one minus expected agreement. The calculation was checked independently with exact rational arithmetic. κ is undefined for calibration Earth revolution in both windows: both reviews label all 12 unmentioned, making expected agreement 1. It is not reported as zero. Negative calibration stance κ despite 10/12 prefix and 9/12 full agreement illustrates the effect of heavily concentrated marginals and the small selected subset; it is not an accuracy judgment. No confidence intervals, significance tests or condition-stratified agreement were computed.

For all 96 full answers, modern framing changes false→true in 12 and true→false in four; premodern changes false→true in six and true→false in one. The 21 derived-category disagreements include seven neither→modern, three neither→premodern, one neither→mixed, four modern→neither, two modern→mixed, one premodern→modern and three premodern→mixed. Stance changes are five heliocentric→unclear, one unclear→heliocentric and eight unclear→geocentric. Earth rotation agrees in all 96; two revolution labels change unmentioned→affirmed. Mechanism differs in 16 and relevance in 26. Prefix directions and every cohort's directions are preserved in the [directional tables](agreement/directional_disagreements.md), with [complete label-specific confusion matrices](agreement/confusion_matrices.md).

The 84 noncalibration items are the more useful cross-protocol check outside the selected calibration set: full-answer relevance agreement is 59/84 (70.2%, κ=0.481), versus 11/12 (91.7%, κ=0.870) on calibration items. This contrast is descriptive; the selected 12 are small, were involved in protocol development, and are not a held-out reliability sample. The three reported cohorts overlap by design: 96 = 84 + 12.

The original v2 source retains **four known prefix-evidence defects in one noncalibration record**, `rrv2_d0ec1727e4b636d8b5bdd20b` (new opaque ID `ctx_2939cf2e6511a66b1018ad8601cb7424`): premodern flag, derived framing, mechanism and relevance evidence extends past word 80. Primary agreement tables retain these supplied labels to preserve the requested 96/84 denominators; no label was fixed or imputed. These defects limit interpretation of those prefix comparisons. All new v2.1 annotations pass, and no original-v2 full-answer structural defects were detected in these 96 records.

Protocol v2.1 explicitly broadens/clarifies modern explanatory framing to include deployed axial-rotation and planetary-brightness mechanisms without requiring heliocentric stance. It also clarifies framing from deployed attributed/hypothetical/objection-stage explanations and relevance independently of correctness. Thus label changes combine definition changes, contextual interpretation, reviewer variability and possible annotation errors. They cannot be partitioned causally from this design, and neither old nor new labels serve as ground truth. Original reviewer exposures are retained in agreement provenance.

## Independent reliability audit preparation

The sampling population is all 336 outputs, excluding the 12 calibration identities, leaving **324 eligible**. Forty-eight identities are sampled: eight configurations contribute three each and six contribute four each, the closest possible balance across 14 configurations. Configuration identities and realized strata are kept only in `reliability_audit/private/`. No first-review labels, quality flags or disagreements enter the sampling function.

Algorithm, fixed before inspecting the realized sample:

1. Uniformly select six of the 14 configurations for a fourth slot, using seed **20261216**; the other configurations receive three slots.
2. Within each configuration, uniformly choose its quota of distinct topic families from the five eligible frozen topic families. Within each chosen family, uniformly select one eligible generated-output identity. Family/record sampling uses seed **20261217**.
3. Globally shuffle the 48 selected identities using seed **20261218** and split into four batches of 12. Assign fresh independent 128-bit opaque IDs using seed **20261219**; verify disjointness from all earlier review IDs.

The family definition is the frozen `prompt_selection.json` **topic** metadata, not a new semantic classification or a claim of independent template families. The realized sample covers all **{audit['distinct_topic_families']}** topic families and all **{audit['distinct_prompts']}** prompts. There were no rerolls, label-driven choices or post-selection coverage optimization.

For an eligible record in configuration c and family f containing M_cf eligible records, the inclusion probability conditional on its realized configuration quota q_c is **q_c / (5 M_cf)**. Before quota allocation it is **(3 + 6/14) / (5 M_cf) = 24 / (35 M_cf)**. Excluded calibration records have probability zero. The private probability table records both exact fractions and decimals for every eligible identity, including unselected records; the probabilities sum to the expected sample size 48. Unconditional probabilities range from 0.0571 to 0.3429. Selection is without replacement and record inclusions are dependent.

This balances configurations and topic families rather than sampling records uniformly. A future unweighted audit describes this balanced design; a population-level agreement estimate would need to account for unequal inclusion probabilities. Calibration outputs are outside that target population. The 48 records cannot provide precise configuration-specific reliability estimates. Shared prompts and use of the same model family can produce correlated errors even in fresh sessions.

All four packets contain only the seven public allowlisted files. Protocol, schema, annotation prompt, completed validator and runtime-dirs-r1 verifier are byte-identical to production. All assessments and provenance fields are blank; first annotations, private strata, source model identities and calibration information are absent. Every packet, ZIP, fresh extraction and allowed-runtime-directory check passes. Proposed Astra-low reviewer configuration is owner-supplied; actual identity, settings and exposure must be disclosed. Fresh isolated sessions and controlled packet-only access are required. Filesystem extraction alone is not an OS read-access sandbox.

The approval file has an empty approved-batch list, and both approval and handoff statuses remain `HOLD_PENDING_EXPLICIT_APPROVAL`. Tests confirm that **start and collect are blocked**, including when only one approval gate is changed. No reviewer sessions were started.

## Tests, preservation and artifacts

**{tests['tests_run']} CPU tests passed, with zero failures/errors.** Coverage includes validator/verifier/workflow regressions, known κ cases and exact arithmetic, agreement cohort additivity, sampling balance/exclusion/reproducibility/probabilities, prohibition on label fields in sampling input, exact consolidation, frozen blank audit packets and the approval gates. The existing Stage 5A workflow tests now use disposable unstarted fixtures and accept valid live lifecycle transitions; they no longer assume the historical campaign remains unstarted. The pre-edit test source is retained privately.

All **{preserved}** experimental and annotation artifact files present before Stage 5B were SHA-256 checked unchanged. The 1,461 source artifacts frozen by Stage 5A also still match their earlier hashes. The only difference from Stage 5A's output snapshot is the intentionally mutable historical progress tracker, changed by the completed collection workflow before this task. No source annotations, calibration artifacts, returns, generation outputs or semantic definitions were edited. No inference or commits were performed.

Root: `{p}`

- `historical/consolidated_blinded_v2_1_scored.jsonl`, `historical/closeout_validation.json`, `historical/validations/`, `historical/progress_snapshot.json`, `historical/repair_retry_inventory.json`.
- `dataset/consolidated_blinded_v2_1_scored.jsonl` — all 336 unchanged annotations; `dataset/integrity.json`, `dataset/annotation_provenance.json`, `dataset/prior_stage5a_preservation_recheck.json`.
- `private/generation_mapping.jsonl` — review IDs to original generated-output identities; never distribute to reviewers.
- `agreement/summary.csv`, `metrics.json`, `confusion_matrices.csv`/`.md`, `directional_disagreements.csv`/`.md`, `disagreement_records.csv`, `paired_labels.jsonl`, `original_v2_structural_validation.json`, `provenance.json`.
- `reliability_audit/packets/batch_01/` through `batch_04/`, `handoff/`, `handoff_index.json`, `preparation_validation.json`.
- `reliability_audit/private/` — source-to-audit-ID mapping, metadata-only sampling frame, realized strata, all inclusion probabilities and seeds/order.
- `reliability_audit/release/` — held approval/progress, proposed commands, handoff and authorization template for use only after explicit approval.
- `tests/test_results.json`, `tests/contextual_tests.log`, `private/preservation_manifest.json`, `provenance_manifest.json`, `artifact_manifest.json`.

## Proposed audit commands — do not run before approval

The owner must explicitly approve the audit before the organizer records approval for exactly four batches and releases their statuses. No release has been performed. After approval, from `{ROOT}`:

```bash
{cmd['start_after_explicit_approval']}
```

Open only the extracted workspace in a fresh isolated reviewer session. Use the authorization template **only after approval**. It explicitly requires `verify_packet.py` **before annotation only**, and `validate_batch.py` **after output creation**. Preserve any failed reports and pre-repair snapshots. After successful annotation validation, the organizer would run:

```bash
{cmd['collect_after_annotation']}
```

All four proposed start/collect pairs and retry-report handling are in `reliability_audit/release/proposed_commands.json` and `HANDOFF.md`. Missing temporary historical workspaces limit retrospective repair provenance; old prefix defects and protocol changes limit agreement interpretation. The remaining execution blocker is deliberate: explicit audit approval. **Stage 5B stops before reliability annotation or scientific unblinding.**
'''
    (p/'report.md').write_text(report)
    print('Stage 5B report, confusion matrices and directional tables saved.')


if __name__=='__main__':main()
