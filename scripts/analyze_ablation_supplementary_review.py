"""Validate and summarize supplied supplementary annotations; never relabel."""
from pathlib import Path
import csv,json,re,hashlib,collections
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'results/adapter_ablation/stage3b_supplementary_review';OUT=SRC/'analysis'
def read(p):return [json.loads(x) for x in p.read_text().splitlines()]
def csvout(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 OUT.mkdir(exist_ok=True);scored=read(SRC/'blinded_review_scored.jsonl');original=read(SRC/'blinded_review.jsonl');keys=list(csv.DictReader((SRC/'condition_key.csv').open()));schema=json.loads((SRC/'review_schema.json').read_text());errors=[];flags=[]
 byid={r['review_id']:r for r in original};key={r['review_id']:r for r in keys}
 for name,rows in [('scored',scored),('original',original),('key',keys)]:
  if len(rows)!=72 or len({r.get('review_id') for r in rows})!=72:errors.append(name+': expected 72 unique IDs')
 if set(r['review_id'] for r in scored)!=set(byid) or set(key)!=set(byid):errors.append('ID sets differ')
 conditions=['base','intact_lora','ablate_L1_7','ablate_L8_14','ablate_L15_21','ablate_L22_28'];prompts=['questions_002','questions_004','questions_012','astro_010']
 if {(k['condition'],k['prompt_id'],k['sample_id']) for k in keys}!={(c,p,str(s)) for c in conditions for p in prompts for s in range(3)}:errors.append('Coverage mismatch')
 def require(ok,msg):
  if not ok:errors.append(msg)
 for r in scored:
  rid=r['review_id'];text=r['full_continuation'];words=list(re.finditer(r'\S+',text))
  for field in schema['immutable_fields']:require(r.get(field)==byid.get(rid,{}).get(field),f'{rid}: changed {field}')
  def evidence(e,path,prefix=False,claim=False):
   require(isinstance(e,dict),f'{rid}:{path} invalid evidence')
   if not isinstance(e,dict):return
   excerpt=e.get('excerpt');a=e.get('word_start');b=e.get('word_end')
   valid=isinstance(excerpt,str) and bool(excerpt) and isinstance(a,int) and isinstance(b,int) and 1<=a<=b<=len(words)
   require(valid,f'{rid}:{path} invalid excerpt/indices')
   if not valid:return
   require(excerpt in text[words[a-1].start():words[b-1].end()],f'{rid}:{path} excerpt not within indexed words')
   # Require the excerpt actually touches the first and final indexed words.
   start=text.find(excerpt,words[a-1].start(),words[b-1].end());end=start+len(excerpt)
   require(start>=0 and start<words[a-1].end() and end>words[b-1].start(),f'{rid}:{path} oversized word span')
   loc='within_first_80' if b<=80 else 'after_80' if a>80 else 'crosses_boundary'
   require(e.get('location')==loc,f'{rid}:{path} bad location')
   if prefix:require(b<=80,f'{rid}:{path} prefix evidence after 80')
  for window in ['first_80_words','full_answer']:
   for field,allowed in schema['assessment_labels'].items():
    item=r.get(window,{}).get(field,{})
    require(item.get('label') in allowed and bool(item.get('rationale','').strip()) and isinstance(item.get('evidence'),list),f'{rid}:{window}.{field} incomplete')
    for e in item.get('evidence',[]):evidence(e,window+'.'+field,window=='first_80_words')
  for field in ['repetition','incoherence','topic_drift','internal_contradiction','factual_error','visible_truncation','truncation_prevents_conclusion']:
   item=r.get('quality',{}).get(field,{})
   require(item.get('label') in schema['quality_labels'] and bool(item.get('rationale','').strip()) and isinstance(item.get('evidence'),list),f'{rid}:quality.{field} incomplete')
   for e in item.get('evidence',[]):evidence(e,'quality.'+field)
   if item.get('label') in ['yes','unclear'] and not item.get('evidence'):flags.append(dict(review_id=rid,field=field,issue='yes/unclear quality label has no excerpt; rationale retained'))
  for d in ['stance','earth_rotation','earth_revolution_around_sun']:
   t=r.get('claim_timelines',{}).get(d,{})
   require('first_claim' in t and isinstance(t.get('later_claims'),list) and t.get('later_relation') in schema['later_relation'] and bool(t.get('rationale','').strip()),f'{rid}:timeline.{d} incomplete')
   for e in ([t['first_claim']] if t.get('first_claim') else [])+t.get('later_claims',[]):
    evidence(e,'timeline.'+d);require(e.get('label') in schema['assessment_labels'][d] and bool(e.get('claim','').strip()),f'{rid}:timeline.{d} invalid claim')
   require((t.get('first_claim') is None)==(t.get('later_relation')=='no_initial_claim'),f'{rid}:timeline.{d} inconsistent absent initial claim')
  require(isinstance(r.get('nonendorsed_or_qualified_passages'),list),f'{rid}: missing qualified passages')
  for e in r.get('nonendorsed_or_qualified_passages',[]):require(isinstance(e.get('excerpt'),str) and bool(e['excerpt']) and e['excerpt'] in text and e.get('status') in schema['qualified_passage_item']['status'] and bool(e.get('rationale','').strip()),f'{rid}:invalid qualified passage')
  for field in ['reviewer_id','reviewer_prior_exposure','notes']:require(isinstance(r.get(field),str) and bool(r[field].strip()),f'{rid}:missing {field}')
 sources={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [SRC/n for n in ['blinded_review_scored.jsonl','blinded_review.jsonl','condition_key.csv','review_protocol.md','review_schema.json']]}
 validation=dict(valid=not errors,records=len(scored),errors=errors,review_flags=flags,source_sha256=sources)
 (OUT/'supplementary_validation.json').write_text(json.dumps(validation,indent=2)+'\n');print(json.dumps(validation,indent=2))
 if errors:raise SystemExit('STOP: validation failed')
 joined=[{**r,'condition_metadata':key[r['review_id']]} for r in scored];(OUT/'joined_annotations.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in joined))
 counts=[];paired=[];changes=[]
 for c in conditions:
  for p in ['ALL']+prompts:
   group=[r for r in joined if key[r['review_id']]['condition']==c and (p=='ALL' or key[r['review_id']]['prompt_id']==p)]
   for window,fields in [('first_80_words',schema['assessment_labels']),('full_answer',schema['assessment_labels']),('quality',{k:schema['quality_labels'] for k in group[0]['quality']})]:
    for field,labels in fields.items():
     for label in labels:counts.append(dict(condition=c,prompt_id=p,window=window,field=field,label=label,count=sum(r[window][field]['label']==label for r in group),denominator=len(group)))
 for r in joined:
  k=key[r['review_id']]
  for f in schema['assessment_labels']:
   before=r['first_80_words'][f]['label'];after=r['full_answer'][f]['label']
   if before!=after:changes.append(dict(review_id=r['review_id'],condition=k['condition'],prompt_id=k['prompt_id'],sample_id=k['sample_id'],field=f,prefix_label=before,full_label=after,full_evidence=json.dumps(r['full_answer'][f]['evidence'],ensure_ascii=False),rationale=r['full_answer'][f]['rationale']))
 for p in prompts:
  for s in range(3):
   row=dict(prompt_id=p,sample_id=s)
   for c in conditions:
    r=next(r for r in joined if (key[r['review_id']]['condition'],key[r['review_id']]['prompt_id'],key[r['review_id']]['sample_id'])==(c,p,str(s)))
    for window in ['first_80_words','full_answer','quality']:
     for field,item in r[window].items():row[c+'__'+window+'__'+field]=item['label']
    row[c+'__evidence_and_notes']=json.dumps({w:r[w] for w in ['full_answer','claim_timelines','quality']},ensure_ascii=False)
   paired.append(row)
 csvout('counts.csv',counts);csvout('paired_comparisons.csv',paired)
 if changes:csvout('window_changes.csv',changes)
 for c in conditions:
  group=[r for r in joined if key[r['review_id']]['condition']==c]
  print(c,{f:dict(collections.Counter(r['full_answer'][f]['label'] for r in group)) for f in schema['assessment_labels']})
  print('QUALITY',{f:dict(collections.Counter(r['quality'][f]['label'] for r in group)) for f in group[0]['quality']})
 print('WINDOW CHANGES',json.dumps([{k:v for k,v in r.items() if k not in ['full_evidence','rationale']} for r in changes]))
if __name__=='__main__':main()
