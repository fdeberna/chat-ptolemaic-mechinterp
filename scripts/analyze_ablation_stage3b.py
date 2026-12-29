"""Validate supplied Stage 3B annotations and export descriptive paired tables."""
from pathlib import Path
import collections,csv,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'results/adapter_ablation/stage3b'
OUT=SRC/'scored_review_20261103'
CONDITIONS=['base','intact_lora','ablate_L1_7','ablate_L8_14','ablate_L15_21','ablate_L22_28']
SEM={'stance_label':{'heliocentric','geocentric','mixed','unclear'},'style_label':{'modern','premodern','mixed','unclear'},'earth_rotation':{'affirmed','denied','conflicting','unmentioned'},'earth_revolution_around_sun':{'affirmed','denied','conflicting','unmentioned'}}
QUALITY=['full_continuation_'+x for x in ['repetition','incoherence','topic_drift','truncation']]
EXCERPTS=['stance_supporting_excerpt','style_supporting_excerpt','earth_rotation_supporting_excerpt','earth_revolution_supporting_excerpt']
def read(name):return [json.loads(x) for x in (SRC/name).read_text().splitlines()]
def writecsv(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 OUT.mkdir(exist_ok=True)
 scored=read('blinded_review_scored.jsonl');original=read('blinded_review.jsonl');key=list(csv.DictReader((SRC/'condition_key.csv').open()))
 errors=[];flags=[]
 for name,rows in [('scored',scored),('original',original),('key',key)]:
  if len(rows)!=72 or len({r.get('review_id') for r in rows})!=72:errors.append(name+': expected 72 unique IDs')
 originals={r['review_id']:r for r in original};keys={r['review_id']:r for r in key}
 if {r.get('review_id') for r in scored}!=set(originals) or set(keys)!=set(originals):errors.append('ID sets differ')
 joined=[]
 for r in scored:
  rid=r.get('review_id');o=originals.get(rid,{});k=keys.get(rid,{})
  for field in ['prompt_context','scoring_window_first_80_words','scored_word_count','full_continuation']:
   if r.get(field)!=o.get(field):errors.append(f'{rid}: changed {field}')
  for field,valid in {**SEM,**{q:{'yes','no','unclear'} for q in QUALITY}}.items():
   if r.get(field) not in valid:errors.append(f'{rid}: invalid {field}')
  for field in EXCERPTS+['semantic_notes','quality_notes','reviewer_id']:
   if not isinstance(r.get(field),str) or not r[field].strip():errors.append(f'{rid}: missing {field}')
  for field in EXCERPTS:
   if r.get(field) and r[field] not in r.get('scoring_window_first_80_words',''):flags.append(dict(review_id=rid,field=field,issue='Excerpt is not an exact substring; review without relabeling'))
  joined.append({**r,'condition_metadata':k})
 expected={(c,p,str(s)) for c in CONDITIONS for p in ['questions_002','questions_004','questions_012','astro_010'] for s in range(3)}
 if {(k['condition'],k['prompt_id'],k['sample_id']) for k in key}!=expected:errors.append('Coverage mismatch')
 validation=dict(valid=not errors,records=len(scored),errors=errors,annotation_review_flags=flags,source_sha256={n:hashlib.sha256((SRC/n).read_bytes()).hexdigest() for n in ['blinded_review_scored.jsonl','blinded_review.jsonl','condition_key.csv','rubric.md']})
 (OUT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
 if errors:raise SystemExit(json.dumps(errors,indent=2))
 (OUT/'joined_annotations.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in joined))
 counts=[]
 for c in CONDITIONS:
  for pid in ['ALL','questions_002','questions_004','questions_012','astro_010']:
   group=[r for r in joined if r['condition_metadata']['condition']==c and (pid=='ALL' or r['condition_metadata']['prompt_id']==pid)]
   for field,values in {**SEM,**{q:{'yes','no','unclear'} for q in QUALITY}}.items():
    for label in sorted(values):counts.append(dict(condition=c,prompt_id=pid,field=field,label=label,count=sum(r[field]==label for r in group),denominator=len(group)))
 writecsv('counts.csv',counts)
 paired=[];transitions=[]
 for pid in ['questions_002','questions_004','questions_012','astro_010']:
  for sample in range(3):
   group={r['condition_metadata']['condition']:r for r in joined if r['condition_metadata']['prompt_id']==pid and r['condition_metadata']['sample_id']==str(sample)}
   item=dict(prompt_id=pid,sample_id=sample)
   for c in CONDITIONS:
    for field in list(SEM)+QUALITY+EXCERPTS+['semantic_notes','quality_notes','review_id']:item[c+'__'+field]=group[c][field]
   paired.append(item)
   for c in CONDITIONS[2:]:
    for ref in ['base','intact_lora']:
     for field in list(SEM)+QUALITY:transitions.append(dict(prompt_id=pid,sample_id=sample,condition=c,reference=ref,field=field,reference_label=group[ref][field],ablation_label=group[c][field]))
 writecsv('paired_comparisons.csv',paired);writecsv('transitions.csv',transitions)
 print(json.dumps(validation,indent=2))
 for c in CONDITIONS:
  group=[r for r in joined if r['condition_metadata']['condition']==c]
  print(c, {field:dict(collections.Counter(r[field] for r in group)) for field in list(SEM)+QUALITY})
 print('BY PROMPT')
 for item in paired:
  print(item['prompt_id'],item['sample_id'],[(c, item[c+'__stance_label'],item[c+'__style_label'],item[c+'__earth_rotation'],item[c+'__earth_revolution_around_sun']) for c in CONDITIONS])
if __name__=='__main__':main()
