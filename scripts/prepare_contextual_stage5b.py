"""Close historical review, consolidate blinded data, compare protocols, prepare held audit."""
import argparse
import copy
import csv
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter, defaultdict

from prepare_contextual_stage5a import (ROOT, RUN, BASE, DEFAULT as STAGE5A, SUPPORT,
    require, read, sha, save, write_rows, blank_row, compare_archive, population)
from validate_contextual_batch import jsonl, validate_batch
from verify_contextual_packet import verify, VERIFIER_REVISION
from assess_layer_localization_calibration import agreement, value, DIMS, WINDOWS

DEFAULT = RUN/'stage5b_v2_1_closeout_20261216'
OLD = ROOT/'results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110'
SEED = 20261216
HOLD = 'HOLD_PENDING_EXPLICIT_APPROVAL'


def csvout(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def validate_campaign(campaign, release, entries, mapping, generated, expected_count, out, label):
    """No condition joins or label statistics; verify independently from frozen packet CLI."""
    tracker=read(release/'progress.json');approval=read(release/'approval.json')
    expected_batches={e['batch'][:-6] for e in entries}
    require(len(entries)==len(tracker['batches'])==expected_count//12, label+' batch count')
    require({r['batch'] for r in tracker['batches']}==expected_batches, label+' tracker coverage')
    require({p.name for p in (release/'returned').iterdir()}==expected_batches, label+' return coverage')
    require(approval['status']=='APPROVED_FOR_ANNOTATION' and set(approval['approved_batches'])==expected_batches, label+' approval mismatch')
    byid={m['review_id']:m for m in mapping};require(len(byid)==len(mapping)==expected_count, label+' mapping coverage')
    rows=[];provenance=[];checks=[];repair=[]
    support={name:sha(BASE/'packets/batch_01'/name) for name in SUPPORT}
    require(support['validate_batch.py']==sha(ROOT/'scripts/validate_contextual_batch.py'), 'Validator differs from frozen production')
    require(support['verify_packet.py']==sha(ROOT/'scripts/verify_contextual_packet.py'), 'Verifier differs from frozen production')
    for entry in sorted(entries,key=lambda e:e['batch']):
        batch=entry['batch'][:-6];packet=campaign/'packets'/batch;returned=release/'returned'/batch
        row=next(r for r in tracker['batches'] if r['batch']==batch);archive=Path(entry['archive'])
        require(row['completion_status']=='RETURNED_STRUCTURALLY_VALID' and row['completed_records']==row['expected_records']==12 and row['structural_validation_status']=='PASSED' and row['packet_integrity_status']=='PASSED',label+' incomplete tracker')
        require(entry['status']=='APPROVED_FOR_ANNOTATION' and row['protocol_version']=='2.1' and row['schema_version']==2 and row['packet_verifier_revision']==VERIFIER_REVISION,label+' version/status mismatch')
        packet_check=verify(packet);pm=read(packet/'packet_manifest.json')
        require(pm['packet_verifier_revision']==VERIFIER_REVISION, 'Manifest revision mismatch')
        require(all(sha(packet/name)==digest for name,digest in support.items()),label+' support differs')
        require(sha(archive)==entry['archive_sha256']==row['archive_sha256'],label+' archive hash mismatch')
        require(sha(packet/'packet_manifest.json')==sha(returned/'packet_manifest.json')==entry['packet_manifest_sha256']==row['packet_manifest_sha256'],label+' returned manifest mismatch')
        require(sha(packet/(batch+'.jsonl'))==entry['blank_sha256']==row['blank_sha256'],label+' template mismatch')
        compare_archive(archive,packet)
        require(set(row['returned_sha256'])=={p.name for p in returned.iterdir()},label+' unexpected returned files')
        require(all(sha(returned/name)==digest for name,digest in row['returned_sha256'].items()),label+' returned hash mismatch')
        template=jsonl(packet/(batch+'.jsonl'));scored=returned/(batch+'_v2_1_scored.jsonl');rs=jsonl(scored)
        schema=read(packet/'review_schema_v2.json');validation=validate_batch(template,rs,schema)
        cli=subprocess.run([sys.executable,'-B',str(packet/'validate_batch.py'),'--schema',str(packet/'review_schema_v2.json'),'--template',str(packet/(batch+'.jsonl')),'--scored',str(scored)],capture_output=True,text=True)
        require(validation['passed'] and cli.returncode==0 and json.loads(cli.stdout)==validation,label+' independent completed-batch failure')
        reports=list(returned.glob('*validation*.json'));require(len(reports)>=2,label+' missing validation reports')
        require(all(read(f)==validation for f in reports),label+' validation-report discrepancy')
        for i,(t,r) in enumerate(zip(template,rs),1):
            m=byid[r['review_id']];g=generated[m['record_id']]
            require(m['batch']==batch+'.jsonl' and g['record_sha256']==m['record_sha256'] and t==blank_row(r['review_id'],g),label+' generation linkage mismatch')
            provenance.append({'review_id':r['review_id'],'population':label,'batch':batch,'batch_position':i,'scored_file':str(scored),'scored_sha256':sha(scored),'manifest_sha256':sha(returned/'packet_manifest.json'),'protocol_version':'2.1','schema_version':2,'reviewer_id':r['reviewer_id'],'reviewer_prior_exposure':r['reviewer_prior_exposure']})
        rows.extend(rs);save(out/label/'validations'/f'{batch}.json',validation)
        checks.append({'batch':batch,'records':12,'packet_check':packet_check,'frozen_cli_completed_validation':validation,'approved_archive_and_manifest_match':True,'source_fields_match':True,'collected_file_hashes':row['returned_sha256']})
        if label=='historical':
            workspace=Path(row['workspace']);inventory=[]
            # Inspect top-level files only. Do not read runtime directories or infer absent history.
            for folder in (returned,workspace):
                if folder.is_dir():
                    for f in sorted(folder.iterdir()):
                        if f.is_file() and any(k in f.name.lower() for k in ('validation','repair','retry','backup','failed')):
                            info={'path':str(f),'sha256':sha(f)}
                            if f.suffix=='.json':
                                try:info['report']=read(f)
                                except ValueError:info['parseable_json']=False
                            inventory.append(info)
            repair.append({'batch':batch,'recorded_workspace':str(workspace),'workspace_available':workspace.is_dir(),'available_artifacts':inventory,'confirmed_pre_post_repairs':[],
                'conclusion':'Only surviving reports establish final structural acceptance. No preserved pre/post scored pair was found; no repair history or semantic invariance is inferred.'})
    require(len(rows)==len({r['review_id'] for r in rows})==expected_count and {r['review_id'] for r in rows}==set(byid),label+' missing/duplicate/unexpected IDs')
    save(out/label/'closeout_validation.json',{'passed':True,'records':expected_count,'unique_ids':expected_count,'expected_ids_present_once':True,'immutable_fields_and_sources_match':True,'tracker_all_collected':True,'protocol_version':'2.1','schema_version':2,'packet_verifier_revision':VERIFIER_REVISION,'semantic_accuracy_validated':False,'checks':checks})
    save(out/label/'progress_snapshot.json',tracker)
    if repair:save(out/label/'repair_retry_inventory.json',{'batches':repair,'limits':'Missing temporary workspaces prevent independent reconstruction of uncollected repair/retry attempts. Successful reports alone do not prove no repair occurred.'})
    return rows,provenance


def historical_agreement(out, historical, mapping, generated):
    old_path=OLD/'contextual_analysis_20261208/consolidated_scored.jsonl'
    old_rows=jsonl(old_path);old_byid={r['review_id']:r for r in old_rows}
    require(len(old_rows)==len(old_byid)==144,'Original corrected v2 coverage')
    schema=read(BASE/'packets/batch_01/review_schema_v2.json')
    bymap={m['review_id']:m for m in mapping};paired=[];templates=[];selected_old=[]
    for new in historical:
        m=bymap[new['review_id']];old=old_byid[m['original_review_id']]
        t=blank_row(old['review_id'],generated[m['record_id']]);templates.append(t);selected_old.append(old)
        for field in schema['immutable_fields']:
            if field!='review_id':require(old[field]==new[field]==t[field],'Original/new immutable mismatch')
        for w in WINDOWS:
            for d in DIMS:
                allowed=[False,True] if d.endswith('_explanatory_frame') else schema['assessment_labels'][d]
                require(value(old,w,d) in allowed and type(value(old,w,d)) is type(allowed[0]),'Invalid original v2 label')
            flags=tuple(old[w][d]['value'] for d in DIMS[:2])
            require(old[w]['framing']['label']=={(True,False):'modern',(False,True):'premodern',(True,True):'mixed',(False,False):'unclear'}[flags], 'Original v2 derived frame mismatch')
        paired.append({'old_review_id':old['review_id'],'new_review_id':new['review_id'],'calibration_member':m['previous_calibration_member'],'old':old,'new':new})
    require(len({p['old_review_id'] for p in paired})==96,'Original v2 pairing duplicate')
    old_validation=validate_batch(templates,selected_old,schema)
    save(out/'agreement/original_v2_structural_validation.json',old_validation)
    stats=[];confusions=[];directions=[];disagreements=[];pair_labels=[]
    for p in paired:
        pair_labels.append({k:p[k] for k in ('old_review_id','new_review_id','calibration_member')} | {
            w:{d:{'v2':value(p['old'],w,d),'v2_1':value(p['new'],w,d)} for d in DIMS} for w in WINDOWS})
    write_rows(out/'agreement/paired_labels.jsonl',pair_labels)
    for group,subset in [('all_96',paired),('noncalibration_84',[p for p in paired if not p['calibration_member']]),('calibration_12',[p for p in paired if p['calibration_member']])]:
        for w in WINDOWS:
            for d in DIMS:
                labels=[False,True] if d.endswith('_explanatory_frame') else schema['assessment_labels'][d]
                a=[value(p['old'],w,d) for p in subset];b=[value(p['new'],w,d) for p in subset]
                result=agreement(a,b,labels);n=len(a)
                # Independent exact-arithmetic check of reused calibration statistic.
                pe=sum((Fraction(a.count(v)*b.count(v),n*n) for v in labels),Fraction(0))
                po=Fraction(sum(x==y for x,y in zip(a,b)),n)
                expected=None if pe==1 else float((po-pe)/(1-pe))
                require(result['cohens_kappa']==expected,'Kappa arithmetic mismatch')
                matrix=result.pop('matrix_historical_rows_new_columns')
                marginal_warning='One or both marginals have no variation; finite kappa is descriptive and uninformative about discrimination.' if len(set(a))<2 or len(set(b))<2 else None
                stat={'cohort':group,'window':w,'dimension':d,**result,'kappa_variation_caveat':marginal_warning,'confusion_matrix_v2_rows_v2_1_columns':matrix}
                stats.append(stat)
                for i,x in enumerate(labels):
                    for j,y in enumerate(labels):
                        entry={'cohort':group,'window':w,'dimension':d,'v2_label':x,'v2_1_label':y,'count':matrix[i][j],'denominator':n}
                        confusions.append(entry)
                        if x!=y:directions.append(entry)
                for p in subset:
                    x,y=value(p['old'],w,d),value(p['new'],w,d)
                    if x!=y:disagreements.append({'cohort':group,'old_review_id':p['old_review_id'],'new_review_id':p['new_review_id'],'window':w,'dimension':d,'v2_label':x,'v2_1_label':y})
    save(out/'agreement/metrics.json',stats)
    csvout(out/'agreement/summary.csv',[{k:v for k,v in s.items() if k not in ('labels','confusion_matrix_v2_rows_v2_1_columns')} for s in stats])
    csvout(out/'agreement/confusion_matrices.csv',confusions);csvout(out/'agreement/directional_disagreements.csv',directions);csvout(out/'agreement/disagreement_records.csv',disagreements)
    # Retain original reviewer disclosures, without conditions or calibrated labels.
    save(out/'agreement/provenance.json',{'comparison':'Corrected contextual v2 historical annotations versus new contextual v2.1 reannotations','original_v2_path':str(old_path),'original_v2_sha256':sha(old_path),'original_v2_protocol_sha256':sha(OLD/'review_protocol_v2.md'),'v2_1_protocol_sha256':sha(BASE/'packets/batch_01/review_protocol_v2_1.md'),'excluded':'Failed heuristic pass, superseded batch versions, earlier style-only labels, and calibration annotations are not used as the original v2 comparator.','old_reviewer_disclosures':[{'old_review_id':p['old_review_id'],'reviewer_id':p['old']['reviewer_id'],'reviewer_prior_exposure':p['old']['reviewer_prior_exposure']} for p in paired],'pairing':'Private historical original_review_id; immutable source texts verified.','original_structural_issues_retained':old_validation['issues'],'cohorts_overlap':'all_96 includes the disjoint noncalibration_84 and calibration_12; these are not independent estimates.','independent_same_protocol_reliability':False,'condition_stratified_agreement':False,'no_judgment_changed':True})
    return stats,old_validation


def sample_audit_metadata(metadata,seed=SEED):
    """Only identity/configuration/family/calibration metadata accepted; no annotations."""
    allowed={'record_id','configuration','family','calibration_member'}
    require(all(set(r)==allowed for r in metadata),'Sampling input must contain metadata only')
    require(len({r['record_id'] for r in metadata})==len(metadata),'Duplicate sampling identity')
    eligible=[r for r in metadata if not r['calibration_member']]
    by_config=defaultdict(list)
    for r in eligible:by_config[r['configuration']].append(r)
    configs=sorted(by_config);require(len(configs)==14 and len(eligible)==324,'Expected 14 configurations and 324 eligible records')
    # Six uniformly selected configurations receive 4 slots; the remaining eight receive 3.
    extra=set(random.Random(seed).sample(configs,6));rng=random.Random(seed+1)
    selected=[];probabilities=[];strata=[]
    for c in configs:
        families=sorted({r['family'] for r in by_config[c]});q=4 if c in extra else 3
        require(len(families)==5 and len(families)>=q,'Frozen topic-family coverage insufficient')
        chosen_families=rng.sample(families,q)
        for family in families:
            candidates=sorted((r for r in by_config[c] if r['family']==family),key=lambda r:r['record_id'])
            selected_id=None
            if family in chosen_families:
                chosen=rng.choice(candidates);selected.append(chosen['record_id']);selected_id=chosen['record_id']
            conditional=Fraction(q,len(families)*len(candidates))
            unconditional=Fraction(48,14*len(families)*len(candidates))
            strata.append({'configuration':c,'family':family,'eligible_records':len(candidates),'configuration_quota':q,'family_selected':family in chosen_families,'selected_record_id':selected_id})
            for r in candidates:probabilities.append({'record_id':r['record_id'],'configuration':c,'family':family,'eligible_family_count':len(candidates),'configuration_quota':q,'selected':r['record_id']==selected_id,'inclusion_probability_conditional_on_configuration_quota':float(conditional),'inclusion_probability_unconditional':float(unconditional),'exact_conditional':str(conditional),'exact_unconditional':str(unconditional)})
    require(len(selected)==len(set(selected))==48,'Audit sample size')
    require(sum(Fraction(p['exact_unconditional']) for p in probabilities)==48,'Expected sample size from inclusion probabilities')
    require(sum(Fraction(p['exact_conditional']) for p in probabilities)==48,'Conditional expected sample size')
    random.Random(seed+2).shuffle(selected)
    return selected,probabilities,strata


def prepare_audit(out,generated,full_mapping,calibration):
    campaign=out/'reliability_audit';source=BASE/'packets/batch_01'
    topics={p['prompt_id']:p['topic'] for p in read(RUN/'reconstruction/prompt_selection.json')['prompts']}
    # Configurations are accessed only in this private sampling step, never joined to labels.
    metadata=[{'record_id':rid,'configuration':g['spec']['condition'],'family':topics[g['prompt_id']],'calibration_member':rid in calibration} for rid,g in generated.items()]
    selected,probabilities,strata=sample_audit_metadata(metadata)
    save(campaign/'private/sampling_metadata.json',metadata)
    csvout(campaign/'private/inclusion_probabilities.csv',probabilities);save(campaign/'private/sampling_strata.json',strata)
    source_by_record={m['record_id']:m for m in full_mapping};id_rng=random.Random(SEED+3)
    previous_ids={m['review_id'] for m in full_mapping}
    for m in jsonl(RUN/'postrun_annotation/private/review_mapping.jsonl'):previous_ids.add(m['review_id'])
    for r in jsonl(OLD/'blinded_review.jsonl'):previous_ids.add(r['review_id'])
    schema=read(source/'review_schema_v2.json');index=[];tracker=[];mapping=[];checks=[]
    for i in range(4):
        batch=f'batch_{i+1:02d}';packet=campaign/'packets'/batch;packet.mkdir(parents=True)
        for name in SUPPORT:shutil.copyfile(source/name,packet/name)
        blanks=[]
        for position,rid in enumerate(selected[i*12:(i+1)*12],1):
            review_id='ctx_'+f'{id_rng.getrandbits(128):032x}'
            require(review_id not in previous_ids,'Audit opaque ID collision');previous_ids.add(review_id)
            blanks.append(blank_row(review_id,generated[rid]))
            mapping.append({'review_id':review_id,'batch':batch+'.jsonl','packet_position':position,'record_id':rid,'first_review_id':source_by_record[rid]['review_id'],'record_path':str(RUN/'conditions'/f'{rid}.json'),'record_sha256':generated[rid]['record_sha256']})
        name=batch+'.jsonl';write_rows(packet/name,blanks)
        require(all(r==blank_row(r['review_id'],generated[mapping[i*12+j]['record_id']]) for j,r in enumerate(blanks)), 'Nonblank or changed audit record')
        manifest={'protocol_version':'2.1','schema_version':2,'packet_verifier_revision':VERIFIER_REVISION,'batch':{'file':name,'records':12,'sha256':sha(packet/name)},'files_sha256':{p.name:sha(p) for p in sorted(packet.iterdir())},'source_records_immutable':True,'annotation_authorization':'HOLD: requires explicit owner approval and fresh reviewer assignment before annotation'}
        save(packet/'packet_manifest.json',manifest);packet_check=verify(packet);blank_check=validate_batch(blanks,blanks,schema,blank=True)
        require(blank_check['passed'],'Audit blank validation failed')
        archive=campaign/'handoff'/f'{batch}_v2_1.zip';archive.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
            for f in sorted(packet.iterdir()):
                info=zipfile.ZipInfo(f.name,date_time=(2026,12,16,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16;z.writestr(info,f.read_bytes())
        compare_archive(archive,packet)
        with tempfile.TemporaryDirectory(prefix='stage5b-packet-validation-') as td:
            temp=Path(td)
            with zipfile.ZipFile(archive) as z:
                for member in z.namelist():(temp/member).write_bytes(z.read(member))
            require(verify(temp)==packet_check,'Audit extraction verification failed')
            for runtime in ('.agents','.aws','.codex','.git'):(temp/runtime).mkdir()
            require(verify(temp)==packet_check,'Runtime directory compatibility failed')
            cli=subprocess.run([sys.executable,'-B',str(temp/'validate_batch.py'),'--schema',str(temp/'review_schema_v2.json'),'--template',str(temp/name),'--scored',str(temp/name),'--blank'],capture_output=True,text=True)
            require(cli.returncode==0 and json.loads(cli.stdout)==blank_check,'Audit frozen blank validator failed')
        entry={'batch':name,'archive':str(archive),'archive_sha256':sha(archive),'blank_sha256':sha(packet/name),'packet_manifest_sha256':sha(packet/'packet_manifest.json'),'status':HOLD,'packet_validation':packet_check,'blank_validation':blank_check}
        index.append(entry);tracker.append({'batch':batch,'release_status':HOLD,'completion_status':'NOT_STARTED','protocol_version':'2.1','schema_version':2,'packet_verifier_revision':VERIFIER_REVISION,'archive':str(archive),'archive_sha256':entry['archive_sha256'],'packet_manifest_sha256':entry['packet_manifest_sha256'],'blank_sha256':entry['blank_sha256'],'expected_records':12,'completed_records':0,'packet_integrity_status':'PASSED','blank_validation_status':'PASSED','structural_validation_status':'PENDING_COMPLETED_BATCH','workspace':None,'semantic_accuracy_validated':False,'owner_supplied_reviewer_configuration':'Astra-low (proposed, subject to audit approval)'})
        checks.append({'batch':batch,'packet_validation':packet_check,'blank_validation':blank_check,'frozen_validator_cli_passed':True,'support_byte_identical_to_production':all(sha(packet/name)==sha(source/name) for name in SUPPORT),'allowlisted_archive_and_runtime_dirs_verified':True})
    write_rows(campaign/'private/review_mapping.jsonl',mapping)
    save(campaign/'private/randomization.json',{'quota_seed':SEED,'family_and_record_seed':SEED+1,'global_shuffle_seed':SEED+2,'opaque_id_seed':SEED+3,'selected_record_ids_in_packet_order':selected,'algorithm':'Uniformly choose 6 of 14 configurations for quota 4; remaining quota 3. Within each configuration sample quota distinct topic families uniformly from its five eligible families; sample one identity uniformly per chosen family. Globally shuffle selected identities; independent 128-bit opaque IDs.','semantic_labels_or_disagreements_used':False,'rerolls_or_coverage_optimization':False,'metadata_source_sha256':sha(RUN/'reconstruction/prompt_selection.json')})
    save(campaign/'handoff_index.json',index)
    save(campaign/'release/approval.json',{'status':HOLD,'approved_batches':[],'prepared_batches':[r['batch'] for r in tracker],'authority':'Stage 5B authorizes preparation only; annotation requires explicit subsequent owner approval.','protocol_version':'2.1','schema_version':2,'packet_verifier_revision':VERIFIER_REVISION,'proposed_reviewer_configuration':'Astra-low; owner-supplied configuration of first review, not independently verified','fresh_independent_sessions_required':True})
    save(campaign/'release/progress.json',{'protocol_version':'2.1','approval_reference':'approval.json','organizer_only':True,'batches':tracker})
    validation={'passed':True,'population':336,'excluded_calibration':12,'eligible':324,'selected':48,'unique_selected':48,'configurations':14,'configuration_allocation_counts':{'configurations_with_3_records':8,'configurations_with_4_records':6},'distinct_topic_families':len({topics[generated[r]['prompt_id']] for r in selected}),'distinct_prompts':len({generated[r]['prompt_id'] for r in selected}),'no_calibration_overlap':not bool(set(selected)&calibration),'all_packets_blank':True,'all_support_files_frozen':True,'status':HOLD,'reviewer_sessions_started':0,'checks':checks}
    require(validation['no_calibration_overlap'],'Audit contains calibration record')
    save(campaign/'preparation_validation.json',validation)
    audit_instructions(campaign)
    return validation


def audit_instructions(campaign):
    commands=[]
    for n in range(1,5):
        b=f'batch_{n:02d}';w=f'/tmp/contextual-v2_1-stage5b/{b}'
        commands.append({'batch':b,'status':HOLD,'organizer_cwd':str(ROOT),'start_after_explicit_approval':f'python -B scripts/manage_contextual_production.py start --campaign-root {campaign} --batch {b} --workspace {w}','workspace':w,'pre_annotation_verification':'python -B verify_packet.py','post_output_validation':f'python -B validate_batch.py --schema review_schema_v2.json --template {b}.jsonl --scored {b}_v2_1_scored.jsonl --report {b}_v2_1_validation.json','collect_after_annotation':f'python -B scripts/manage_contextual_production.py collect --campaign-root {campaign} --batch {b} --workspace {w}'})
    save(campaign/'release/proposed_commands.json',commands)
    # Reuse authorized historical instructions only as a clearly held future template.
    text=(STAGE5A/'historical/release/ANNOTATION_AUTHORIZATION.md').read_text()
    (campaign/'release/ANNOTATION_AUTHORIZATION_AFTER_APPROVAL.md').write_text('HOLD — do not paste or execute this template until the owner explicitly approves the reliability audit.\n\n'+text)
    lines=['# Reliability audit — on hold\n','Preparation does not authorize annotation. Both campaign approval and all handoff statuses are HOLD_PENDING_EXPLICIT_APPROVAL; approved_batches is empty. The existing organizer start and collect commands reject this state. No release transition has been executed.\n','After explicit owner approval, the organizer must record that approval, authorize exactly batches 01–04 in release/approval.json, and update their handoff-index/release statuses while preserving all packet/ZIP bytes and hashes. Use the existing start/collect workflow. Do not bypass the gate.\n','Require a genuinely fresh isolated reviewer session per packet, without prior annotation conversations, first-review judgments, this organizer folder, sampling strata, calibration artifacts or condition identities. Proposed Astra-low configuration is owner-supplied and should be confirmed on approval; record actual identity/prior exposure honestly. Fresh sessions improve procedural separation but do not make model-family errors independent or enforce OS read isolation.\n','verify_packet.py runs before annotation only, before any output files. validate_batch.py runs after scored-output creation in completed mode (never --blank). Use the unchanged protocol and schema. Preserve failed reports and before/after scored snapshots for any repairs.\n']
    for c in commands:lines.append(f'## {c["batch"]} — proposed commands after approval\n\nFrom `{ROOT}`:\n\n```bash\n{c["start_after_explicit_approval"]}\n```\n\nOpen a fresh isolated session rooted only at `{c["workspace"]}`. Paste the authorization template only after explicit approval. After successful completed-batch validation, collect from the organizer terminal:\n\n```bash\n{c["collect_after_annotation"]}\n```\n')
    lines.append('For a successful retry, append `--validation-report ACTUAL_SUCCESSFUL_REPORT.json`. Run organizer start/collect serially. Temporary workspaces must be preserved through collection; copy repair provenance privately before removing them. Return only the scored JSONL, successful report and original manifest. Do not annotate further batches or compute outcomes.\n')
    (campaign/'release/HANDOFF.md').write_text('\n'.join(lines))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,default=DEFAULT);out=ap.parse_args().output.absolute()
    require(not out.exists(),'Use a new Stage 5B output directory')
    protected={str(p):sha(p) for p in (ROOT/'results/adapter_ablation').rglob('*') if p.is_file()}
    # Stage 5A progress is intentionally mutable; every other snapshot artifact must still match.
    snapshot=read(STAGE5A/'artifact_manifest.json')['files_sha256']
    changed=[p for p,h in snapshot.items() if sha(STAGE5A/p)!=h]
    require(set(changed)<= {'historical/release/progress.json'},'Unexpected Stage 5A artifact change')
    prior_preserved=read(STAGE5A/'private/source_preservation.json')['preexisting_files_sha256']
    require(all(Path(p).is_file() and sha(Path(p))==h for p,h in prior_preserved.items()),
            'An artifact frozen by Stage 5A changed before Stage 5B')
    generated,genmanifest,production_ids,historical_ids=population()
    hm=jsonl(STAGE5A/'historical/private/review_mapping.jsonl')
    pm=[m for m in jsonl(RUN/'postrun_annotation/private/review_mapping.jsonl') if m['role']=='new']
    calibration={m['record_id'] for m in hm if m['previous_calibration_member']}
    original_calibration={m['record_id'] for m in jsonl(RUN/'postrun_annotation/private/review_mapping.jsonl') if m['role']=='calibration'}
    require(len(calibration)==12 and calibration==original_calibration and calibration<=historical_ids,'Historical calibration coverage')
    hist,hprov=validate_campaign(STAGE5A/'historical',STAGE5A/'historical/release',read(STAGE5A/'historical/handoff_index.json'),hm,generated,96,out,'historical')
    prod,pprov=validate_campaign(BASE,BASE/'production_release',[e for e in read(BASE/'handoff_index.json') if e['batch']!='batch_21.jsonl'],pm,generated,240,out,'production')
    require(prod==jsonl(STAGE5A/'production/consolidated_blinded_v2_1_scored.jsonl'),'Previously validated production consolidation changed')
    require({m['record_id'] for m in pm}==production_ids and {m['record_id'] for m in hm}==historical_ids,'Generation population coverage')
    full=prod+hist;mapping=[]
    for role,source in [('production',pm),('historical',hm)]:
        for m in source:mapping.append({'review_id':m['review_id'],'record_id':m['record_id'],'record_path':m['record_path'],'record_sha256':m['record_sha256'],'population':role,'batch':m['batch'],'original_v2_review_id':m.get('original_review_id'),'previous_calibration_member':m['record_id'] in calibration})
    require(len(full)==len({r['review_id'] for r in full})==len({m['record_id'] for m in mapping})==336,'Full unique coverage')
    require({m['record_id'] for m in mapping}==set(generated),'Full source omissions/extras')
    write_rows(out/'historical/consolidated_blinded_v2_1_scored.jsonl',hist)
    write_rows(out/'dataset/consolidated_blinded_v2_1_scored.jsonl',full)
    write_rows(out/'private/generation_mapping.jsonl',mapping)
    save(out/'dataset/annotation_provenance.json',pprov+hprov)
    integrity={'passed':True,'historical_records':96,'production_records':240,'full_unique_review_ids':336,'distinct_intended_generation_ids':336,'overlap':0,'missing':0,'unexpected':0,'historical_calibration_identities_once':12,'blinded_artifact_has_no_condition_fields':True,'all_immutable_fields_match_generations':True,'protocol_version':'2.1','schema_version':2,'verifier_revision':VERIFIER_REVISION,'stage5a_snapshot_changes':changed,'artifact_order':'Production batch 01–20 then historical batch 01–08, original within-batch order; parsed records unchanged.','semantic_accuracy_validated':False}
    save(out/'dataset/integrity.json',integrity)
    stats,old_validation=historical_agreement(out,hist,hm,generated)
    audit=prepare_audit(out,generated,mapping,calibration)
    require(all(Path(p).is_file() and sha(Path(p))==h for p,h in protected.items()),'Original artifact changed')
    save(out/'private/preservation_manifest.json',{'all_existing_artifacts_unchanged':True,'files_checked':len(protected),'existing_files_sha256':protected})
    sources=[Path(__file__),ROOT/'scripts/prepare_contextual_stage5a.py',ROOT/'scripts/assess_layer_localization_calibration.py',ROOT/'scripts/manage_contextual_production.py',ROOT/'scripts/validate_contextual_batch.py',ROOT/'scripts/verify_contextual_packet.py']
    save(out/'provenance_manifest.json',{'stage':'5B','implementation_sha256':{str(p):sha(p) for p in sources},'generation_manifest_sha256':sha(RUN/'postrun_annotation/consolidated_generation_manifest.jsonl'),'stage5a_artifact_manifest_sha256':sha(STAGE5A/'artifact_manifest.json'),'protocol_version':'2.1','schema_version':2,'verifier_revision':VERIFIER_REVISION,'reviewer_configuration':'Astra-low, owner-supplied; not independently verified','condition_access':'Generation configuration metadata used privately for explicitly authorized sampling balance only; no condition-outcome joins or condition-level agreement/outcome calculations.','annotation_performed':False,'scientific_unblinding_performed':False,'all_source_artifacts_preserved':True})
    print(json.dumps({'passed':True,'historical':96,'consolidated':336,'audit_blank_records':48,'audit_status':HOLD,'original_v2_structural_issues':len(old_validation['issues']),'preserved_files':len(protected),'output':str(out)}))


if __name__=='__main__':main()
