"""Validate Stage3B coverage and export review artifacts without judging text."""
from pathlib import Path
import csv,hashlib,json,random,re,shutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/adapter_ablation/stage3b'
FIELDS=['stance_label','stance_supporting_excerpt','earth_rotation','earth_rotation_supporting_excerpt','earth_revolution_around_sun','earth_revolution_supporting_excerpt','style_label','style_supporting_excerpt','semantic_notes','full_continuation_repetition','full_continuation_incoherence','full_continuation_topic_drift','full_continuation_truncation','quality_notes','reviewer_id']
def csvout(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 cfg=json.loads((OUT/'experiment_config.json').read_text());rows=[json.loads(p.read_text()) for p in (OUT/'conditions').glob('*.json')]
 inventory=list(csv.DictReader((OUT/'module_inventory.csv').open()))
 references=json.loads((OUT/'reused_references.json').read_text());new_ids={r['condition_id'] for r in rows};assert len(rows)==48
 rows+=references;cfg['conditions']={'base':list(range(1,29)),'intact_lora':[],**cfg['conditions']}
 expected={(c,p,s) for c in cfg['conditions'] for p in cfg['selection']['selected_prompt_ids'] for s in [0,1,2]}
 assert len(rows)==72 and {(r['condition'],r['prompt_id'],r['sample_id']) for r in rows}==expected
 assert len({r['condition_id'] for r in rows})==72
 for r in rows:
  assert r['disabled_saved_layers']==cfg['conditions'][r['condition']]
  if r['condition_id'] in new_ids:assert r['run_identifier']==cfg['run_identifier']
  assert r['disabled_modules']==[x['expected_peft_module_path'] for x in inventory if int(x['saved_layer']) in r['disabled_saved_layers']]
  group=[a for a in rows if a['prompt_id']==r['prompt_id'] and a['sample_id']==r['sample_id']]
  assert len({a['sample_seed'] for a in group})==1 and all(a['input_ids']==r['input_ids'] and a['generation_config']==r['generation_config'] for a in group)
 original=[json.loads(x) for x in (ROOT/'results/adapter_ablation/stage3a/generations.jsonl').read_text().splitlines()]
 assert all(r==next(x for x in original if x['condition_id']==r['condition_id']) for r in references)
 for path,digest in cfg['sources'].items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
 (OUT/'generations.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in sorted(rows,key=lambda x:x['condition_id'])))
 csvout('generations.csv',[{k:v for k,v in r.items() if not isinstance(v,(dict,list))} for r in rows])
 rng=random.Random(20261102);ordered=sorted(rows,key=lambda r:r['condition_id']);rng.shuffle(ordered);review=[];key=[]
 for r in ordered:
  rid=f'{rng.getrandbits(96):024x}';words=list(re.finditer(r'\S+',r['continuation']));window=r['continuation'] if len(words)<=80 else r['continuation'][:words[79].end()]
  review.append(dict(review_id=rid,prompt_context=r['prompt_text'],scoring_window_first_80_words=window,scored_word_count=min(80,len(words)),full_continuation=r['continuation'],**{k:'' for k in FIELDS}))
  refs={a['condition']:a['condition_id'] for a in rows if a['prompt_id']==r['prompt_id'] and a['sample_id']==r['sample_id']}
  key.append(dict(review_id=rid,condition_id=r['condition_id'],condition=r['condition'],prompt_id=r['prompt_id'],sample_id=r['sample_id'],sample_seed=r['sample_seed'],disabled_saved_layers=json.dumps(r['disabled_saved_layers']),base_reference=refs['base'],intact_lora_reference=refs['intact_lora']))
 if (OUT/'blinded_review.jsonl').exists():
  old=[json.loads(x) for x in (OUT/'blinded_review.jsonl').read_text().splitlines()];assert all(not r.get(k) for r in old for k in FIELDS),'Preserve supplied annotations'
 (OUT/'blinded_review.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in review));csvout('blinded_review.csv',review);csvout('condition_key.csv',key)
 examples=['# Stage3B: all continuations','', 'Development outputs; no behavioral labels assigned.','']
 for pid in cfg['selection']['selected_prompt_ids']:
  for s in [0,1,2]:
   group=[r for r in rows if r['prompt_id']==pid and r['sample_id']==s];examples += [f'## {pid} / sample{s}', '',group[0]['prompt_text'],'']
   for c in cfg['conditions']:
    r=next(r for r in group if r['condition']==c);examples += [f'### {c}', '',r['continuation'],'']
 (OUT/'examples.md').write_text('\n'.join(examples))
 paired=[]
 for pid in cfg['selection']['selected_prompt_ids']:
  for sample in [0,1,2]:
   item={'prompt_id':pid,'sample_id':sample}
   for condition in cfg['conditions']:
    r=next(r for r in rows if (r['prompt_id'],r['sample_id'],r['condition'])==(pid,sample,condition))
    item[condition+'_condition_id']=r['condition_id'];item[condition+'_continuation']=r['continuation']
   paired.append(item)
 csvout('paired_comparisons.csv',paired)
 resources=[json.loads(p.read_text()) for p in OUT.glob('resources_*.json')]
 result=dict(complete=True,total_conditions=72,reused=24,new_generations=48,stage3b_run=True,stage3c_run=False,labels_supplied=False,elapsed_seconds=sum(r['elapsed_seconds'] for r in resources),peak_gpu_allocated_bytes=max(r['peak_allocated_bytes'] for r in resources),peak_gpu_reserved_bytes=max(r['peak_reserved_bytes'] for r in resources),peak_host_ram_bytes=max(r['peak_host_ram_bytes'] for r in resources),failures=len(list(OUT.glob('failure_*.json'))))
 (OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
 text=f'''# Stage 3B: fixed seven-block LoRA ablations

Completed: 48 new generations and 24 unchanged Stage 3A base/intact references,
72 comparison records. Four development prompts × three historical sample IDs ×
four groups: saved L1–7, L8–14, L15–21, L22–28 (decoder indices 0–6, 7–13,
14–20, 21–27). Each group disables 49 LoRA modules, on every prompt and decode
token, using the Step 2 validated scoped controller. Adapter state restoration
and absence of residual-stream steering hooks were checked after every generation.
No Stage 3C suffix ablations or reserved prompts were run.

## Rationale and interpretation

Stage 3A showed no clear stance recovery after single-layer ablation, with many
unclear stance labels, while premodern style largely persisted. This predefined
group test examines whether removing a larger set of adapter contributions changes
that pattern. Style is the primary interpretable outcome; stance, separate Earth
rotation/revolution claims, and quality must be evaluated separately. Omission is
not denial; historical vocabulary is not necessarily endorsed geocentrism.

No behavioral labels or efficacy conclusions are assigned here. All outputs,
including poor and ambiguous ones, are retained in examples.md. The shuffled
blinded_review.jsonl uses the unchanged first-80-word rubric, with full-continuation
quality fields, and blank labels for independent review. condition_key.csv is
separate. The generating session is not claimed to be blinded. The 24 reused
references are not new evidence. Three decoding realizations are not three
independent prompts. Group effects need not equal sums of individual layer effects.
One group reverting toward base would not identify a unique stored mechanism.
Review this stage before considering any further experiment.

## Configuration and validation

Frozen Qwen2.5-7B revision d149729398750b98c0af14eb82c78cfe92750796,
existing final adapter, NF4 double quantization, FP16 base compute, FP32 adapter
parameters, SDPA, CUDA only, one model instance, batch 1, inference mode, fresh
KV cache per call. Sampling temperature 0.6, top_p 0.9, top_k 50, max_new_tokens
150, repetition_penalty 1.1, no_repeat_ngram_size 4. Plain text tokenization,
EOS/PAD 151643, and historical derived seeds are unchanged; RNGs reset each call.
Full effective settings and source hashes accompany the records.

The four groups partition all 196 adapter modules. Coverage, exact module lists,
paired input tokens/settings/seeds, source hashes and unique condition IDs are
validated. References preserve their original tokens, text, IDs, metadata and
run identifiers; reused_references.json is a snapshot of the Stage 3A records.
The original results and annotations remain untouched.

Elapsed {result['elapsed_seconds']/60:.2f} minutes; GPU allocation/reservation peaks
{result['peak_gpu_allocated_bytes']/2**30:.2f}/{result['peak_gpu_reserved_bytes']/2**30:.2f} GiB;
peak host RSS {result['peak_host_ram_bytes']/2**30:.2f} GiB.
Recorded failures: {result['failures']}. GPU allocator measurements exclude driver
and CUDA-context memory. Host RSS includes loading and file-backed memory. Resource
time includes loading and the new run, not the historical cost of reused references.

## Reproduction

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_stage3b.py
python -B scripts/report_ablation_stage3b.py
```

The runner resumes compatible atomic per-condition checkpoints. Preserve the
frozen preset, development_selection.json, reused_references.json,
experiment_config.json, module_inventory.csv, rubric.md, reconstruction scripts,
conditions directory, effective_generation_config.json and resource records.
Artifact locations and absolute source hashes are in experiment_config.json.
'''
 (OUT/'report.md').write_text(text);shutil.copy2(__file__,OUT/'reconstruction'/Path(__file__).name);print(json.dumps(result,indent=2))
if __name__=='__main__':main()
