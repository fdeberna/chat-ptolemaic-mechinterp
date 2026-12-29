"""Prepare joint blinded review of six existing ablation/timing conditions."""
from pathlib import Path
import json,csv,hashlib,random,re,copy
R=Path(__file__).resolve().parents[1];D=R/'results/adapter_ablation';OUT=D/'joint_timing_ablation_review'
CONDS={'base':('l1_7_reserved_confirmation','base'),'intact_lora':('l1_7_reserved_confirmation','intact_lora'),'later_only':('stage3b','ablate_L1_7'),'early_only':('l1_7_only_followup','only_L1_7'),'early_prompt_only':('l1_7_timing_followup','prompt_only'),'early_decode_only':('l1_7_timing_followup','decode_only')}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return [json.loads(x) for x in p.read_text().splitlines()]
def main():
 assert not OUT.exists(),'Refuse overwrite'
 protocol_hashes={};schema_hashes={};protocols={};schemas={};records=[];previous=[];source_hashes={}
 for c,(dirname,source_condition) in CONDS.items():
  p=D/dirname;protocol=p/'review_protocol.md';schema=p/'review_schema.json';protocol_hashes[c]=sha(protocol);schema_hashes[c]=sha(schema);protocols[c]=protocol.read_bytes();schemas[c]=schema.read_bytes()
  generations=[g for g in read(p/'generations.jsonl') if g['condition']==source_condition];key=list(csv.DictReader((p/'condition_key.csv').open()));km={x['condition_id']:x for x in key}
  assert len(generations)==24
  for g in generations:
   assert g['condition']==source_condition
   k=km[g['condition_id']];assert k['prompt_id']==g['prompt_id'] and k['sample_id']==str(g['sample_id'])
   record=dict(condition=c,prompt_id=g['prompt_id'],sample_id=str(g['sample_id']),sample_seed=g['sample_seed'],prompt=g['prompt_text'],continuation=g['continuation'],input_ids=g['input_ids'],generated_token_ids=g['generated_token_ids'],source_path=str(p/'conditions'/f"{g['condition_id']}.json"),source_condition_id=g['condition_id'])
   records.append(record)
  for f in p.rglob('*'):
   if f.is_file() and ('blinded_review_scored.jsonl'==f.name or f.name in ['generations.jsonl','condition_key.csv','review_protocol.md','review_schema.json']):source_hashes[str(f)]=sha(f)
  scoredpaths=list(p.glob('**/blinded_review_scored.jsonl'));scored=[]
  for q in scoredpaths:scored+=read(q)
  sk={r['review_id']:r for r in csv.DictReader((p/'condition_key.csv').open())}
  oldkey={r.get('condition_id'):r for r in key}
  for ann in scored:
   # Save old judgment against its originating source condition/prompt/sample.
   kk=sk.get(ann['review_id'])
   if kk and kk.get('condition')==source_condition:previous.append(dict(condition=c,prompt_id=kk['prompt_id'],sample_id=kk['sample_id'],old_review_id=ann['review_id'],annotation=ann))
 check=[(sha(D/x/'review_protocol.md'),sha(D/x/'review_schema.json')) for x in sorted({v[0] for v in CONDS.values()})]
 assert len(set(protocol_hashes.values()))==1 and len(set(schema_hashes.values()))==1,'Rubric/schema differ materially'
 assert len(records)==144 and len(previous)==144,(len(records),len(previous))
 expected={(c,p,str(s)) for c in CONDS for p in json.loads((D/'l1_7_reserved_confirmation/prompt_selection.json').read_text())['selected_prompt_ids'] for s in range(3)}
 assert {(r['condition'],r['prompt_id'],r['sample_id']) for r in records}==expected
 # Ensure exact prompt text and seeds agree across each six-condition block.
 for p in {r['prompt_id'] for r in records}:
  for s in ['0','1','2']:
   block=[r for r in records if r['prompt_id']==p and r['sample_id']==s]
   assert len({r['prompt'] for r in block})==len({r['sample_seed'] for r in block})==1
 # Deduplicate exact prompt+continuation only.
 groups={}
 for r in records:groups.setdefault((r['prompt'],r['continuation']),[]).append(r)
 template=json.loads((D/'l1_7_reserved_confirmation/blinded_review.jsonl').read_text().splitlines()[0]);fields=['first_80_words','full_answer','claim_timelines','nonendorsed_or_qualified_passages','quality','reviewer_id','reviewer_prior_exposure','notes']
 items=[];key=[];mapping=[]
 rng=random.Random(2026110506)
 for (prompt,text),origins in groups.items():
  words=list(re.finditer(r'\S+',text));prefix=text if len(words)<=80 else text[:words[79].end()]
  rid=f'joint_{rng.getrandbits(128):032x}'
  items.append(dict(review_id=rid,prompt_context=prompt,full_continuation=text,first_80_word_text=prefix,generated_word_count=len(words),first_80_word_count=min(80,len(words)),**{f:copy.deepcopy(template[f]) for f in fields}))
  mapping.append(dict(review_id=rid,originating_records=[{k:r[k] for k in ['condition','prompt_id','sample_id','sample_seed','source_path','source_condition_id']} for r in origins]))
 assert len(items)<=144
 rng.shuffle(items);fresh={r['review_id']:r for r in items}
 # mapping follows review IDs (not shuffled condition blocks)
 for m in mapping:assert m['review_id'] in fresh
 OUT.mkdir(parents=True)
 (OUT/'blinded_review.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in items))
 shutil=None
 (OUT/'review_protocol.md').write_bytes(protocols['base']);(OUT/'review_schema.json').write_bytes(schemas['base'])
 with (OUT/'private_condition_key.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['review_id','originating_records_json']);w.writeheader();w.writerows([dict(review_id=m['review_id'],originating_records_json=json.dumps(m['originating_records'])) for m in mapping])
 (OUT/'private_previous_annotations.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in previous))
 (OUT/'source_manifest.json').write_text(json.dumps(dict(condition_sources={c:{'directory':v[0],'condition':v[1]} for c,v in CONDS.items()},source_hashes=source_hashes,protocol_sha256=protocol_hashes,schema_sha256=schema_hashes,shuffle_seed=2026110506,source_record_count=144,unique_review_items=len(items),deduplicated_records=144-len(items)),indent=2)+'\n')
 duplicates=[m for m in mapping if len(m['originating_records'])>1]
 (OUT/'preparation_report.md').write_text(f'''# Joint adapter-ablation and timing review preparation

Prepared from saved outputs only. No generation, scoring or label reinterpretation.
Coverage: 6 conditions × 8 prompts × 3 samples = 144 linked records. All prompt
texts and per-sample seeds agree across the six conditions. Exactly {len(items)}
unique prompt-plus-continuation items are shown; {144-len(items)} duplicated source
records are collapsed. Duplicates require exact equality of both prompt and full
continuation. Different prompts are never merged. The private key maps each shown
item to every originating condition/prompt/sample and source record.

All source experiment protocol files have SHA256 {next(iter(protocol_hashes.values()))};
all schemas have SHA256 {next(iter(schema_hashes.values()))}. They are byte-identical,
so no schema merge or reinterpretation was needed. Inputs preserve prompt context,
full continuation, exact first-80-word window and counts. Review annotations are
blank. Condition names, paths, old review IDs, old labels, rationales and notes are
excluded from evaluator JSONL. IDs are freshly opaque and all conditions were
shuffled together using seed 2026110506. Source paths/hashes and previous judgments
are in private files; do not give them to the evaluator.

Source provenance and hashes: source_manifest.json. Previous available annotations
are preserved by source condition in private_previous_annotations.jsonl. The
reviewer receives only review_protocol.md, review_schema.json and blinded_review.jsonl.
The experiment set is exploratory and uses previously inspected prompts.
''')
 print('records',len(records),'deduplicated items',len(items),'duplicates',144-len(items),'previous annotations',len(previous))
if __name__=='__main__':main()
