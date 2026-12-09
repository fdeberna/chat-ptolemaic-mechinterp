from pathlib import Path
import json,csv,random,hashlib,copy,re
R=Path(__file__).resolve().parents[1];S=R/'results/adapter_ablation/l1_7_reserved_confirmation';O=R/'results/adapter_ablation/l1_7_only_followup'
def main():
 rows=[json.loads(p.read_text()) for p in (O/'conditions').glob('*.json')];assert len(rows)==24
 refs=[json.loads(x) for x in (S/'generations.jsonl').read_text().splitlines()]
 for p,h in json.loads((O/'reference_hashes.json').read_text()).items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 template=json.loads((S/'blinded_review.jsonl').read_text().splitlines()[0]);review=[];key=[];index=[]
 random.Random(20261104).shuffle(rows)
 for i,r in enumerate(rows):
  assert r['disabled_saved_layers']==list(range(8,29)) and len(r['disabled_modules'])==147
  rid=hashlib.sha256(('early_only'+r['condition_id']).encode()).hexdigest()[:32];v=copy.deepcopy(template);w=list(re.finditer(r'\S+',r['continuation']))
  v.update(review_id=rid,prompt_context=r['prompt_text'],full_continuation=r['continuation'],first_80_word_text=r['continuation'] if len(w)<=80 else r['continuation'][:w[79].end()],generated_word_count=len(w),first_80_word_count=min(80,len(w)));review.append(v)
  key.append(dict(review_id=rid,condition_id=r['condition_id'],prompt_id=r['prompt_id'],sample_id=r['sample_id'],condition='only_L1_7'))
  item=dict(prompt_id=r['prompt_id'],sample_id=r['sample_id'],sample_seed=r['sample_seed'],only_L1_7=str(O/'conditions'/f"{r['condition_id']}.json"))
  for x in refs:
   if (x['prompt_id'],x['sample_id'])==(r['prompt_id'],r['sample_id']):item[x['condition']]=str(S/'conditions'/f"{x['condition_id']}.json")
  assert len(item)==7;index.append(item)
 for name,data in [('generations.jsonl',rows),('blinded_review.jsonl',review)]: (O/name).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in data))
 for name,data in [('condition_key.csv',key),('comparison_index.csv',index)]:
  with (O/name).open('w',newline='') as f:
   z=csv.DictWriter(f,fieldnames=data[0]);z.writeheader();z.writerows(data)
 inv=list(csv.DictReader((O/'module_inventory.csv').open()));resources=[json.loads(p.read_text()) for p in O.glob('resources_*.json')]
 manifest=dict(configuration=json.loads((O/'experiment_config.json').read_text()),resources=resources,active_modules=[x['expected_peft_module_path'] for x in inv if int(x['saved_layer'])<=7],disabled_modules=rows[0]['disabled_modules'],failures=len(list(O.glob('failure*'))),count=24,reference_hashes=json.loads((O/'reference_hashes.json').read_text()))
 (O/'manifest.json').write_text(json.dumps(manifest,indent=2))
 (O/'report.md').write_text('''# Complementary early-adapter follow-up

Completed 24 new outputs on the same eight inspected prompts and three sample IDs.
L1–7 (zero-based blocks 0–6): 49 active LoRA modules with original scaling.
L8–28 (blocks 7–27): 147 disabled LoRA modules. All transformer blocks operate.
The scoped mask covers prefill and all decode steps; the validated controller
restores state in finally, including exceptions. No steering hooks are installed.
Reference configuration, seeds, prompt text and token IDs were checked before
inference. Source reference files and annotations have unchanged hashes.

This is a follow-up on inspected prompts. Framing is the primary outcome; stance,
Earth motion and quality require separate review. No behavioral labels assigned.
The copied review protocol/schema are unchanged, including their original scope
wording; this review package contains only the 24 new continuations.

Pass ONLY review_protocol.md, review_schema.json and blinded_review.jsonl to a
separate evaluator. Keep condition_key.csv and comparison_index.csv private.
Manifest.json contains configuration, source hashes, module names and resources.
The per-condition records include seeds, token IDs, text, timing and peak memory.

Reproduction:
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_early_only.py
python -B scripts/report_ablation_early_only.py
''')
if __name__=='__main__':main()
