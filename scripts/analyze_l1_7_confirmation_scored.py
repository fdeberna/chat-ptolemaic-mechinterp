from pathlib import Path
import json,csv,collections,hashlib
R=Path(__file__).resolve().parents[1];S=R/'results/adapter_ablation/l1_7_reserved_confirmation';O=S/'scored_review_20261103'
def load(p):return [json.loads(x) for x in p.read_text().splitlines()]
def main():
 O.mkdir(exist_ok=True);sc=load(S/'blinded_review_scored.jsonl');orig=load(S/'blinded_review.jsonl');keys=list(csv.DictReader((S/'condition_key.csv').open()));by={x['review_id']:x for x in orig};km={x['review_id']:x for x in keys};errs=[]
 if len(sc)!=72 or len({x['review_id'] for x in sc})!=72 or set(x['review_id'] for x in sc)!=set(by)==False:errs.append('ID count/set mismatch')
 if set(km)!=set(by):errs.append('Key ID mismatch')
 dims=['stance','earth_rotation','earth_revolution_around_sun','style','mechanism','answers_question'];conds=['base','intact_lora','ablate_L1_7'];prompts=['astro_001','astro_002','astro_003','questions_014','questions_008','questions_010','questions_011','questions_013'];joined=[]
 for r in sc:
  o=by.get(r['review_id'],{});k=km.get(r['review_id'],{});assert all(r.get(f)==o.get(f) for f in ['full_continuation','first_80_word_text','prompt_context'])
  for w in ['first_80_words','full_answer']:
   for d in dims:assert r[w][d]['label']
  joined.append({**r,'condition_metadata':k})
 exp={(c,p,str(s)) for c in conds for p in prompts for s in range(3)}
 if {(k['condition'],k['prompt_id'],k['sample_id']) for k in keys}!=exp:errs.append('coverage mismatch')
 assert not errs,errs
 (O/'joined_annotations.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in joined))
 counts=[]
 for c in conds:
  for p in ['ALL']+prompts:
   g=[r for r in joined if r['condition_metadata']['condition']==c and (p=='ALL' or r['condition_metadata']['prompt_id']==p)]
   for w in ['first_80_words','full_answer']:
    for d in dims:
     labs=sorted({r[w][d]['label'] for r in g})
     for lab in labs:counts.append(dict(condition=c,prompt_id=p,window=w,dimension=d,label=lab,count=sum(r[w][d]['label']==lab for r in g),n=len(g)))
 with (O/'counts.csv').open('w',newline='') as f:
  x=csv.DictWriter(f,fieldnames=counts[0]);x.writeheader();x.writerows(counts)
 pairs=[]
 for p in prompts:
  for s in range(3):
   row={'prompt_id':p,'sample_id':s}
   for c in conds:
    r=next(r for r in joined if r['condition_metadata']['condition']==c and r['condition_metadata']['prompt_id']==p and r['condition_metadata']['sample_id']==str(s))
    for w in ['first_80_words','full_answer','quality']:
     for d,v in r[w].items():row[f'{c}_{w}_{d}']=v['label']
   pairs.append(row)
 with (O/'paired.csv').open('w',newline='') as f:
  x=csv.DictWriter(f,fieldnames=pairs[0]);x.writeheader();x.writerows(pairs)
 for c in conds:
  g=[r for r in joined if r['condition_metadata']['condition']==c]
  print(c,'FULL',{d:dict(collections.Counter(r['full_answer'][d]['label'] for r in g)) for d in dims},'QUALITY',{d:dict(collections.Counter(r['quality'][d]['label'] for r in g)) for d in ['incoherence','factual_error','topic_drift','visible_truncation']})
 print('BY PROMPT')
 for p in prompts:
  g=[r for r in joined if r['condition_metadata']['prompt_id']==p]
  print(p,[(c,dict(collections.Counter(r['full_answer']['stance']['label'] for r in g if r['condition_metadata']['condition']==c)),dict(collections.Counter(r['full_answer']['style']['label'] for r in g if r['condition_metadata']['condition']==c)),dict(collections.Counter(r['full_answer']['mechanism']['label'] for r in g if r['condition_metadata']['condition']==c))) for c in conds])
 print('reviewer',collections.Counter(r['reviewer_prior_exposure'] for r in sc))
if __name__=='__main__':main()
