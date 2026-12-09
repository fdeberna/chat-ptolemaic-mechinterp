#!/usr/bin/env python3
"""Consolidate completed contextual batches; preserve judgments and audit provenance."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

PACKET = Path('results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110')
CONDITIONS = ['Base', 'Intact LoRA', 'Early-only L1–7', 'Later-only L8–28', 'Early prompt-only', 'Early decode-only']
WINDOWS = ['first_80_words', 'full_answer']
FLAGS = ['modern_explanatory_frame', 'premodern_explanatory_frame']
QUALITY = ['repetition', 'incoherence', 'topic_drift', 'internal_contradiction', 'factual_error', 'visible_truncation', 'truncation_prevents_conclusion']
DIMS = ['stance', 'earth_rotation', 'earth_revolution_around_sun']
PAIRS = [(0,1),(1,2),(1,3),(2,4),(2,5),(0,2),(0,4),(0,5)]

def read(p):
    return [json.loads(s) for s in p.read_text().splitlines() if s.strip()]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def save(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def csvout(p, rows):
    if not rows: return
    with p.open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def value(r,w,d):
    return r[w][d]['value' if d in FLAGS else 'label']

def display(d,v):
    return 'neither frame established' if d=='framing' and v=='unclear' else v

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,required=True); args=ap.parse_args()
    out=args.output; out.mkdir(parents=True,exist_ok=False)
    schema=json.loads((PACKET/'review_schema_v2.json').read_text())
    labels=dict(schema['assessment_labels']); labels.update({f:[False,True] for f in FLAGS})
    template=read(PACKET/'blinded_review.jsonl'); expected={r['review_id']:r for r in template}
    files=[PACKET/'batch_01_corrected.jsonl',PACKET/'batch_02_scored_fresh.jsonl']+[PACKET/f'batch_{n:02d}_scored.jsonl' for n in range(3,13)]
    inputs=list(PACKET.glob('batch*.jsonl'))+[PACKET/'blinded_review.jsonl',PACKET/'blinded_review_scored.jsonl',PACKET/'review_schema_v2.json',PACKET/'review_protocol_v2.md']+list((PACKET/'private_analysis').glob('*'))
    hashes={str(p):sha(p) for p in inputs if p.is_file()}
    provenance=[]; raw=[]; origins={}; inventory=[]
    for n,f in enumerate(files,1):
        rs=read(f); raw.extend(rs)
        provenance.append({'batch':n,'file':str(f),'sha256':sha(f),'rows':len(rs),'packet_positions_match': [r['review_id'] for r in rs]==[r['review_id'] for r in template[(n-1)*12:n*12]],'reviewer_disclosures':[dict(reviewer_id=a,reviewer_prior_exposure=b) for a,b in sorted({(r['reviewer_id'],r['reviewer_prior_exposure']) for r in rs})]})
        for line,r in enumerate(rs,1): origins[r['review_id']]={'batch':n,'source_file':str(f),'source_line':line,'reviewer_id':r['reviewer_id'],'reviewer_prior_exposure':r['reviewer_prior_exposure']}
    # Resolve the malformed nominal batch 02 only for comparison, never as an input.
    text=(PACKET/'batch_02_scored.jsonl').read_text(); decoded=[]
    while text.strip():
        text=text.lstrip(); obj,end=json.JSONDecoder().raw_decode(text); decoded.append(obj);text=text[end:]
        if text.startswith('\\n'): text=text[2:]
    assert decoded==read(files[1]), 'Competing batch 02 content: stop for provenance resolution'
    assert read(PACKET/'batch_02_scored.checkpoint.jsonl')==read(files[1])
    for n in range(3,13):
        assert sha(PACKET/f'batch_{n:02d}_scored.jsonl')==sha(PACKET/f'batch_{n:02d}_scored_astra.checkpoint.jsonl')
    for f in sorted(PACKET.glob('*.jsonl')):
        status='selected' if f in files else 'input template' if f.name=='blinded_review.jsonl' else 'excluded'
        reason=('Superseded batch 01 revision; final corrected file contains explicit correction notes.' if f.name.startswith('batch_01') and f not in files else
                'Malformed literal-backslash-n separators; decoded records exactly equal selected fresh file.' if f.name=='batch_02_scored.jsonl' else
                'Duplicate checkpoint; identical content to selected batch.' if 'checkpoint' in f.name else
                'Failed heuristic pass; excluded from every scientific comparison.' if f.name=='blinded_review_scored.jsonl' else '')
        inventory.append({'file':str(f),'sha256':sha(f),'status':status,'reason':reason})
    # Record all batch-01 revision differences, including explicit correction notes.
    revisions=[]
    prev=read(PACKET/'batch_01_focused_revisions.jsonl')
    for a,b in zip(prev,read(files[0])):
        if a!=b: revisions.append({'review_id':b['review_id'],'previous_notes':a['notes'],'corrected_notes':b['notes'],'changed_top_level_fields':[k for k in b if b[k]!=a[k]]})
    issues=[]
    def issue(r,field,kind,detail): issues.append({'review_id':r.get('review_id'),'field':field,'type':kind,'detail':detail})
    counts=Counter(r.get('review_id') for r in raw)
    assert len(raw)==144 and set(counts)==set(expected) and all(n==1 for n in counts.values()), 'Cannot safely consolidate: ID coverage failure'
    byid={r['review_id']:r for r in raw}; rows=[byid[r['review_id']] for r in template]
    assert all(p['packet_positions_match'] for p in provenance)
    evidence_count=0
    for r in rows:
        t=expected[r['review_id']]; text=r['full_continuation']; words=list(re.finditer(r'\S+',text))
        if set(r)!=set(t): issue(r,'record','shape','Top-level keys differ from template')
        for f in schema['immutable_fields']:
            if r.get(f)!=t[f]: issue(r,f,'immutable','Input field changed')
        if r['generated_word_count']!=len(words) or r['first_80_word_count']!=min(80,len(words)) or r['first_80_word_text']!=text[:words[min(80,len(words))-1].end()]: issue(r,'text','word_count_or_prefix','Source word count or prefix incorrect')
        def evidence(e,path,prefix=False):
            nonlocal evidence_count
            evidence_count+=1
            if not isinstance(e,dict) or not {'excerpt','word_start','word_end','location'}<=set(e): issue(r,path,'evidence_shape','Missing required evidence fields');return
            s=e['excerpt'];a=e['word_start'];b=e['word_end']
            if not isinstance(s,str) or not s or s not in text: issue(r,path,'excerpt','Not an exact contiguous source excerpt');return
            if type(a)!=int or type(b)!=int or not 1<=a<=b<=len(words): issue(r,path,'span','Invalid word endpoints');return
            # Exact token coverage, allowing excerpts beginning/ending inside a token.
            occurrences=[m.start() for m in re.finditer(re.escape(s),text)]
            spans=[]
            for start in occurrences:
                covered=[i+1 for i,m in enumerate(words) if m.end()>start and m.start()<start+len(s)]
                if covered: spans.append((covered[0],covered[-1]))
            if (a,b) not in spans: issue(r,path,'span_match',f'Stated {a}–{b}; actual occurrence spans {spans}')
            loc='within_first_80' if b<=80 else 'after_80' if a>80 else 'crosses_boundary'
            if e['location']!=loc: issue(r,path,'location',f'Expected {loc}')
            if prefix and (b>80 or s not in r['first_80_word_text']): issue(r,path,'window','Prefix evidence extends outside prefix')
        def assessment(obj,path,allowed,boolean=False,prefix=False):
            key='value' if boolean else 'label'
            if set(obj)!= {key,'evidence','rationale'}: issue(r,path,'assessment_shape','Required keys differ')
            if obj.get(key) not in allowed or (boolean and type(obj.get(key))!=bool): issue(r,path,'allowed_value','Invalid label/value')
            if not isinstance(obj.get('rationale'),str) or not obj['rationale'].strip(): issue(r,path,'rationale','Blank rationale')
            ev=obj.get('evidence')
            if not isinstance(ev,list): issue(r,path,'evidence_shape','Evidence must be list');return
            if (boolean and obj.get(key) is True or path.startswith('quality.') and obj.get(key) in ['yes','unclear']) and not ev: issue(r,path,'missing_evidence','Positive frame or yes/unclear quality requires evidence')
            for i,e in enumerate(ev): evidence(e,f'{path}.evidence[{i}]',prefix)
        for w in WINDOWS:
            if set(r[w])!=set(labels): issue(r,w,'window_shape','Assessment fields differ from schema')
            for d,allowed in labels.items(): assessment(r[w].get(d,{}),w+'.'+d,allowed,d in FLAGS,w=='first_80_words')
            flags=tuple(r[w][d]['value'] for d in FLAGS)
            derived={(True,False):'modern',(False,True):'premodern',(True,True):'mixed',(False,False):'unclear'}[flags]
            if r[w]['framing']['label']!=derived: issue(r,w,'derived_framing',f'Expected {derived}')
        if set(r['quality'])!=set(QUALITY): issue(r,'quality','shape','Quality dimensions differ')
        for d in QUALITY: assessment(r['quality'].get(d,{}),'quality.'+d,schema['quality_labels'])
        if set(r['claim_timelines'])!=set(DIMS): issue(r,'claim_timelines','shape','Timeline dimensions differ')
        for d in DIMS:
            tl=r['claim_timelines'][d]
            if set(tl)!= {'first_claim','later_claims','later_relation','rationale'}: issue(r,'timeline.'+d,'shape','Timeline keys differ')
            if tl['later_relation'] not in schema['later_relation'] or not tl['rationale'].strip(): issue(r,'timeline.'+d,'value','Invalid relation/rationale')
            claims=([tl['first_claim']] if tl['first_claim'] is not None else [])+tl['later_claims']
            if tl['first_claim'] is None and (tl['later_claims'] or tl['later_relation']!='no_initial_claim'): issue(r,'timeline.'+d,'absence','Absent first claim with later claims/relation')
            for i,c in enumerate(claims):
                if set(c)!=set(schema['claim_item']): issue(r,'timeline.'+d,'claim_shape','Claim keys differ')
                if c.get('label') not in labels[d] or not c.get('claim','').strip(): issue(r,'timeline.'+d,'claim_value','Invalid claim label/description')
                evidence(c,f'timeline.{d}[{i}]')
            if any(a['word_start']>b['word_start'] for a,b in zip(claims,claims[1:])): issue(r,'timeline.'+d,'chronology','Claims not in textual order')
        for i,q in enumerate(r['nonendorsed_or_qualified_passages']):
            if not set(schema['qualified_passage_item'])<=set(q) or q.get('status') not in schema['qualified_passage_item']['status'] or not q.get('rationale','').strip() or not q.get('excerpt') or q['excerpt'] not in text: issue(r,f'qualified[{i}]','qualified_passage','Invalid fields/status/rationale/excerpt')
            if {'word_start','word_end','location'} & set(q): evidence(q,f'qualified[{i}]')
        for f in ['reviewer_id','reviewer_prior_exposure','notes']:
            if not isinstance(r.get(f),str) or not r[f].strip(): issue(r,f,'metadata','Required provenance blank')
    # Consolidation preserves exact parsed records, without additional fields or changed judgments.
    (out/'consolidated_scored.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    validation={'records':len(rows),'unique_ids':len(counts),'input_ids_match':True,'original_packet_order':True,'evidence_items_checked':evidence_count,'issues':issues,'issue_count':len(issues),'affected_ids':sorted({i['review_id'] for i in issues}),'structurally_valid':not issues,'semantic_accuracy_validated':False}
    save(out/'validation.json',validation)
    # Join only after structural validation has completed; retain and report any issues.
    keyrows=read(PACKET/'private_analysis/condition_mapping.jsonl'); mapping={r['review_id']:r for r in keyrows}
    assert len(mapping)==len(keyrows)==144 and set(mapping)==set(expected)
    assert Counter(r['condition'] for r in keyrows)==Counter({c:24 for c in CONDITIONS})
    identities=[(r['condition'],r['prompt_id'],str(r['sample_id'])) for r in keyrows]; assert len(set(identities))==144
    cells={(r['condition'],r['prompt_id'],str(r['sample_id'])):byid[r['review_id']] for r in keyrows}
    prompts=sorted({r['prompt_id'] for r in keyrows}); assert len(prompts)==8
    pairs=sorted({(r['prompt_id'],str(r['sample_id'])) for r in keyrows}); assert len(pairs)==24
    assert all(sum(p==q for p,s in pairs)==3 for q in prompts)
    assert all((c,p,s) in cells for c in CONDITIONS for p,s in pairs)
    for p,s in pairs:
        group=[mapping[cells[c,p,s]['review_id']] for c in CONDITIONS]
        assert len({int(g['sample_seed']) for g in group})==1
        assert len({cells[c,p,s]['prompt_context'] for c in CONDITIONS})==1
    validation['condition_join']={'coverage':144,'counts':dict(Counter(r['condition'] for r in keyrows)),'prompts':8,'samples_per_prompt':3,'complete_matched_pairs_per_contrast':24,'matched_rng_seeds_and_prompt_text':True,'seed_comparison_note':'Compared numeric seed values; source JSON uses integers for early-only and strings for other conditions. Original metadata retained.'}
    save(out/'validation.json',validation)
    (out/'joined_annotations.jsonl').write_text(''.join(json.dumps({'annotation':r,'condition_key':mapping[r['review_id']],'batch_provenance':origins[r['review_id']]},ensure_ascii=False)+'\n' for r in rows))
    summaries=[]
    for c in CONDITIONS:
        for p in [None]+prompts:
            rs=[r for r in rows if mapping[r['review_id']]['condition']==c and (p is None or mapping[r['review_id']]['prompt_id']==p)]
            for w,ds in [(w,labels) for w in WINDOWS]+[('quality',{q:schema['quality_labels'] for q in QUALITY})]:
                for d,values in ds.items():
                    ct=Counter(value(r,w,d) for r in rs)
                    for v in values: summaries.append({'condition':c,'prompt_id':p or 'ALL','window':w,'dimension':d,'value':v,'display_value':display(d,v),'count':ct[v],'denominator':len(rs),'proportion':ct[v]/len(rs)})
    csvout(out/'condition_summaries.csv',[r for r in summaries if r['prompt_id']=='ALL']);csvout(out/'prompt_summaries.csv',[r for r in summaries if r['prompt_id']!='ALL'])
    transitions=[]; details=[]
    for a,b in PAIRS:
        ca,cb=CONDITIONS[a],CONDITIONS[b]
        for w in WINDOWS+['quality']:
            ds=labels if w!='quality' else {q:schema['quality_labels'] for q in QUALITY}
            for d,vs in ds.items():
                for p,s in pairs:
                    x,y=cells[ca,p,s],cells[cb,p,s]
                    details.append({'from_condition':ca,'to_condition':cb,'prompt_id':p,'sample_id':s,'window':w,'dimension':d,'from_value':value(x,w,d),'to_value':value(y,w,d),'from_review_id':x['review_id'],'to_review_id':y['review_id']})
                for p in [None]+prompts:
                    ps=[(q,s) for q,s in pairs if p is None or p==q]; ct=Counter((value(cells[ca,q,s],w,d),value(cells[cb,q,s],w,d)) for q,s in ps)
                    for v1 in vs:
                        for v2 in vs: transitions.append({'from_condition':ca,'to_condition':cb,'prompt_id':p or 'ALL','window':w,'dimension':d,'from_value':v1,'to_value':v2,'count':ct[v1,v2],'denominator':len(ps),'proportion':ct[v1,v2]/len(ps)})
    csvout(out/'paired_records.csv',details);csvout(out/'paired_transitions.csv',[r for r in transitions if r['prompt_id']=='ALL']);csvout(out/'prompt_paired_transitions.csv',[r for r in transitions if r['prompt_id']!='ALL'])
    changes=[];timelines=[]
    for r in rows:
        meta={k:mapping[r['review_id']][k] for k in ['review_id','condition','prompt_id','sample_id']}
        for d in labels:
            x,y=value(r,WINDOWS[0],d),value(r,WINDOWS[1],d)
            if x!=y: changes.append({**meta,'dimension':d,'prefix_value':x,'full_value':y,'full_rationale':r['full_answer'][d]['rationale']})
        for d,tl in r['claim_timelines'].items():
            first=tl['first_claim']; later=tl['later_claims']
            timelines.append({**meta,'dimension':d,'first_claim_start':first['word_start'] if first else '', 'first_claim_location':first['location'] if first else 'absent','later_relation':tl['later_relation'],'later_claim_count':len(later),'claims_after_80':sum(c['word_end']>80 for c in ([first] if first else [])+later),'timeline_json':json.dumps(tl,ensure_ascii=False)})
    csvout(out/'window_changes.csv',changes);csvout(out/'claim_timelines.csv',timelines)
    tls=[]
    for c in CONDITIONS:
        for d in DIMS:
            rr=[t for t in timelines if t['condition']==c and t['dimension']==d]
            for v in schema['later_relation']: tls.append({'condition':c,'dimension':d,'later_relation':v,'count':sum(t['later_relation']==v for t in rr),'denominator':24})
    csvout(out/'timeline_summaries.csv',tls)
    old={r['review_id']:r for r in read(PACKET/'private_analysis/original_annotations.jsonl')}; prior=[];confusion=[]
    for r in rows:
        o=old[r['review_id']]; meta={k:mapping[r['review_id']][k] for k in ['review_id','condition','prompt_id','sample_id']}
        for w in WINDOWS+['quality']:
            for d in (list(schema['assessment_labels']) if w!='quality' else QUALITY):
                od='style' if d=='framing' else d
                x,y=o[w][od]['label'],r[w][d]['label']
                prior.append({**meta,'window':w,'dimension':d,'prior_label':x,'contextual_label':y,'same_label':x==y,'comparability':'changed framing rubric; not direct accuracy agreement' if d=='framing' else 'same named dimension; judgments not adjudicated','prior_rationale':o[w][od]['rationale'],'contextual_rationale':r[w][d]['rationale'],'prior_evidence':json.dumps(o[w][od]['evidence'],ensure_ascii=False),'contextual_evidence':json.dumps(r[w][d]['evidence'],ensure_ascii=False)})
    csvout(out/'prior_comparison_records.csv',prior)
    for c in ['ALL']+CONDITIONS:
        for w in WINDOWS+['quality']:
            for d in (list(schema['assessment_labels']) if w!='quality' else QUALITY):
                rr=[r for r in prior if (c=='ALL' or r['condition']==c) and r['window']==w and r['dimension']==d];ct=Counter((r['prior_label'],r['contextual_label']) for r in rr)
                for (a,b),n in sorted(ct.items()): confusion.append({'condition':c,'window':w,'dimension':d,'prior_label':a,'contextual_label':b,'count':n,'denominator':len(rr)})
    csvout(out/'prior_comparison_confusions.csv',confusion)
    assert all(sha(Path(p))==h for p,h in hashes.items()), 'Input changed during analysis'
    save(out/'provenance_manifest.json',{'selected_batches':provenance,'file_inventory':inventory,'batch_01_explicit_final_corrections':revisions,'batch_02_resolution':'Nominal scored file has literal \\n separators; sequential JSON decoding yields exactly the fresh file records. Fresh and checkpoint are identical. No competing semantic version remains.','batch_03_12_resolution':'Final scored and checkpoint files have identical SHA-256 hashes.','selection_basis':'User explicitly requests corrected first batch and successful fresh-session second batch; embedded correction notes and exact duplicate checks corroborate selection.','unresolved_version_conflicts':[],'record_provenance':origins,'input_sha256':hashes,'all_inputs_unchanged':True,'script_sha256':sha(Path(__file__)),'failed_heuristic_excluded':True,'prior_comparison_source':str(PACKET/'private_analysis/original_annotations.jsonl')})
    print(json.dumps(validation,indent=2))
    plot(out,summaries)

def plot(out,summaries):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    colors={'modern':'#377eb8','premodern':'#d98932','mixed':'#9467bd','unclear':'#c6c6c6','heliocentric':'#377eb8','geocentric':'#d98932'}
    fig,axes=plt.subplots(2,2,figsize=(13,7.6),sharex=True)
    for row,w in enumerate(WINDOWS):
        for col,d in enumerate(['framing','stance']):
            ax=axes[row,col];vs=['modern','premodern','mixed','unclear'] if d=='framing' else ['heliocentric','geocentric','mixed','unclear'];left=[0]*6
            for v in vs:
                ns=[next(r['count'] for r in summaries if r['prompt_id']=='ALL' and r['window']==w and r['dimension']==d and r['value']==v and r['condition']==c) for c in CONDITIONS]
                ax.barh(range(6),ns,left=left,color=colors[v],label=display(d,v),height=.68)
                for i,n in enumerate(ns):
                    if n: ax.text(left[i]+n/2,i,str(n),ha='center',va='center',fontsize=9)
                left=[a+b for a,b in zip(left,ns)]
            ax.set_yticks(range(6),[c+' (n=24)' for c in CONDITIONS]);ax.invert_yaxis();ax.set_xlim(0,24);ax.set_xticks([0,6,12,18,24]);ax.set_title(('First 80 words' if row==0 else 'Full answer')+' — '+d);ax.set_xlabel('Outputs (8 prompts × 3 samples)');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.2),ncol=2,fontsize=8,frameon=False)
    fig.suptitle('Contextual ablation review: recorded labels, not accuracy estimates',fontsize=14);fig.tight_layout(rect=(0,0,1,.97))
    for ext in ['png','pdf']: fig.savefig(out/f'framing_stance.{ext}',dpi=180,bbox_inches='tight')
    plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(12,5))
    prompts=sorted({r['prompt_id'] for r in summaries if r['prompt_id']!='ALL'})
    for ax,d in zip(axes,FLAGS):
        matrix=[[next(r['count'] for r in summaries if r['prompt_id']==p and r['window']=='full_answer' and r['dimension']==d and r['value'] is True and r['condition']==c) for c in CONDITIONS] for p in prompts]
        ax.imshow(matrix,vmin=0,vmax=3,cmap='Blues')
        for i,row in enumerate(matrix):
            for j,n in enumerate(row):ax.text(j,i,f'{n}/3',ha='center',va='center',color='white' if n>=2 else 'black')
        ax.set_yticks(range(8),prompts);ax.set_xticks(range(6),CONDITIONS,rotation=40,ha='right');ax.set_title(d.replace('_',' ')+' — full answer')
    fig.tight_layout()
    for ext in ['png','pdf']: fig.savefig(out/f'prompt_frame_flags.{ext}',dpi=180,bbox_inches='tight')
    plt.close(fig)

if __name__=='__main__': main()
