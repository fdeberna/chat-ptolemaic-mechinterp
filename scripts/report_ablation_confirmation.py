"""Export/validate fixed confirmation outputs, leaving behavioral labels blank."""
from pathlib import Path
import csv,json,hashlib,random,re,shutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/adapter_ablation/l1_7_reserved_confirmation'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def csvout(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 cfg=json.loads((OUT/'experiment_config.json').read_text());sel=cfg['selection'];conditions=['base','intact_lora','ablate_L1_7'];rows=[json.loads(p.read_text()) for p in (OUT/'conditions').glob('*.json')]
 expected={(c,p,s) for c in conditions for p in sel['selected_prompt_ids'] for s in [0,1,2]}
 assert len(rows)==72 and len({r['condition_id'] for r in rows})==72 and {(r['condition'],r['prompt_id'],r['sample_id']) for r in rows}==expected
 inv=list(csv.DictReader((OUT/'module_inventory.csv').open()))
 for r in rows:
  assert r['run_identifier']==cfg['run_identifier'] and not r['reused_condition_id']
  assert r['disabled_saved_layers']==cfg['conditions'][r['condition']]
  assert r['disabled_modules']==[x['expected_peft_module_path'] for x in inv if int(x['saved_layer']) in r['disabled_saved_layers']]
  assert r['generated_tokens']==len(r['generated_token_ids']) and 0<r['generated_tokens']<=150
  group=[x for x in rows if (x['prompt_id'],x['sample_id'])==(r['prompt_id'],r['sample_id'])]
  assert len(group)==3 and all((x['input_ids'],x['sample_seed'],x['generation_config'])==(r['input_ids'],r['sample_seed'],r['generation_config']) for x in group)
 for path,digest in cfg['sources'].items():assert sha(Path(path))==digest
 rows.sort(key=lambda r:(sel['selected_prompt_ids'].index(r['prompt_id']),r['sample_id'],conditions.index(r['condition'])))
 (OUT/'generations.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
 csvout('generations.csv',[{k:v for k,v in r.items() if not isinstance(v,(list,dict))} for r in rows])
 # Reuse the unscored full-answer template only; never read supplementary scores.
 template_path=ROOT/'results/adapter_ablation/stage3b_supplementary_review/blinded_review.jsonl'
 template=json.loads(template_path.read_text().splitlines()[0]);fields=['first_80_words','full_answer','claim_timelines','nonendorsed_or_qualified_passages','quality','reviewer_id','reviewer_prior_exposure','notes']
 assert template['reviewer_id']=='' and all(v['label']=='' for v in template['full_answer'].values())
 ordered=list(rows);rng=random.Random(2026110308);rng.shuffle(ordered);reviews=[];keys=[]
 for r in ordered:
  words=list(re.finditer(r'\S+',r['continuation']));prefix=r['continuation'] if len(words)<=80 else r['continuation'][:words[79].end()];rid=f'conf_{rng.getrandbits(128):032x}'
  reviews.append(dict(review_id=rid,prompt_context=r['prompt_text'],full_continuation=r['continuation'],first_80_word_text=prefix,generated_word_count=len(words),first_80_word_count=min(80,len(words)),**{f:template[f] for f in fields}))
  keys.append(dict(review_id=rid,condition_id=r['condition_id'],condition=r['condition'],prompt_id=r['prompt_id'],sample_id=r['sample_id'],sample_seed=r['sample_seed'],disabled_saved_layers=json.dumps(r['disabled_saved_layers'])))
 assert len({r['review_id'] for r in reviews})==72
 reviewtext=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in reviews)
 if (OUT/'blinded_review.jsonl').exists():assert (OUT/'blinded_review.jsonl').read_text()==reviewtext,'Preserve modified review records'
 (OUT/'blinded_review.jsonl').write_text(reviewtext);csvout('condition_key.csv',keys)
 examples=['# All reserved-prompt confirmation continuations','','Unscored; all outputs retained. Do not give this condition-labeled file to the reviewer.',''];paired=[]
 for pid in sel['selected_prompt_ids']:
  for sample in [0,1,2]:
   group=[r for r in rows if (r['prompt_id'],r['sample_id'])==(pid,sample)];examples.extend([f'## {pid} / sample{sample}','',group[0]['prompt_text'],'']);pair=dict(prompt_id=pid,sample_id=sample)
   for r in group:
    examples.extend([f"### {r['condition']}",'',r['continuation'],'']);pair[r['condition']+'_condition_id']=r['condition_id'];pair[r['condition']+'_continuation']=r['continuation']
   paired.append(pair)
 (OUT/'examples.md').write_text('\n'.join(examples));csvout('paired_comparisons.csv',paired)
 resources=[json.loads(p.read_text()) for p in OUT.glob('resources_*.json')]
 result=dict(complete=True,new_generations=72,reused=0,unique_prompts=8,samples_per_prompt=3,condition_count=3,source_hashes_verified=True,paired_token_seed_config_checks=True,exact_module_sets=True,labels_assigned=False,elapsed_seconds=sum(r['elapsed_seconds'] for r in resources),peak_gpu_allocated_bytes=max(r['peak_allocated_bytes'] for r in resources),peak_gpu_reserved_bytes=max(r['peak_reserved_bytes'] for r in resources),peak_host_ram_bytes=max(r['peak_host_ram_bytes'] for r in resources),failures=len(list(OUT.glob('failure_*.json'))))
 (OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
 shutil.copy2(__file__,OUT/'reconstruction'/Path(__file__).name)
 manifest=dict(sources=cfg['sources'],blank_template_source=str(template_path),blank_template_sha256=sha(template_path),reporter_sha256=sha(Path(__file__)),reviewer_package=['review_protocol.md','review_schema.json','blinded_review.jsonl'],not_for_reviewer=['condition_key.csv','source_manifest.json','report.md','examples.md','confirmation_plan.md'],outputs={n:sha(OUT/n) for n in ['blinded_review.jsonl','condition_key.csv','review_protocol.md','review_schema.json']})
 (OUT/'source_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 csvout('reservation_usage.csv',[dict(prompt_id=p['prompt_id'],prior_partition=p['partition'],new_status='consumed_fixed_l1_7_confirmation',topic=p['topic'],run_identifier=cfg['run_identifier']) for p in sel['prompts']])
 (OUT/'report.md').write_text(f'''# Fixed L1–7 reserved-prompt confirmation — generation report

Completed all 72 new outputs: eight prompts × three historical sample IDs × base,
intact LoRA and L1–7 ablation. No reused answers, failures: {result['failures']}.
No behavioral labels or efficacy conclusions are assigned before independent review.

## Selection and scope

Frozen from reserved wording before inference: astro_001, astro_002, astro_003,
questions_014 (retrograde); questions_008 (daily motion), questions_010 (annual
motion), questions_011 (Mercury/Venus), questions_013 (planetary brightness).
Original wording is preserved, including historical register. No historical
continuations were inspected for selection; only prompt/seed metadata was read.
Four retrograde variants test wording generalization, not four independent topics.
The original partition file remains unchanged. reservation_usage.csv records these
eight consumed prompts: 88 of the original 96 remain reserved for future use.

## Implementation and checks

The Step 2 validated controller is unchanged. L1–7 disables all 49 adapter modules
in decoder blocks 0–6, on every prompt and cached decode token. Base disables all
196 adapter modules; intact disables none. Each call uses a fresh cache and resets
Python/NumPy/Torch/CUDA RNGs to the historical derived seed. Adapter state and
absence of residual steering hooks are checked before/after every generation.

One frozen PEFT model instance on CUDA, batch 1, inference mode, no offloading.
Pinned Qwen2.5-7B and final adapter from the frozen reproduced preset; NF4 double
quantization, FP16 base compute, FP32 adapter weights, SDPA. Sampling T=0.6,
top_p=0.9, top_k=50, max_new_tokens=150, repetition_penalty=1.1,
no_repeat_ngram_size=4. Plain tokenizer, EOS/PAD151643. Exact versions, source
hashes, seeds, model revision and effective settings are preserved in configs.
Coverage, IDs, exact disabled modules, paired input tokens/seeds/configs and source
hashes passed. Prior results remain unchanged. No suffixes, tuning or extra prompts.

## Resources

Elapsed {result['elapsed_seconds']/60:.2f} minutes including model loading;
peak allocated/reserved GPU memory {result['peak_gpu_allocated_bytes']/2**30:.2f}/
{result['peak_gpu_reserved_bytes']/2**30:.2f} GiB; host RSS peak
{result['peak_host_ram_bytes']/2**30:.2f} GiB. Allocator peaks exclude CUDA context
and driver memory; host RSS includes loading/file-backed memory. Per-condition
runtime and session resource records are saved. No model instances remain in the
runner after process exit.

## Independent review next

Provide ONLY review_protocol.md, review_schema.json and blinded_review.jsonl to a
reviewer without prior exposure to these outputs or conditions. Do not provide
this report, examples, condition key, old labels or manifests. Request
blinded_review_scored.jsonl with IDs/text unchanged, all fields completed, and
reviewer prior exposure disclosed. No scored file is created by this runner.
The full-answer protocol was frozen before inference; prefix judgments, late claims,
contradictions, mechanisms, answer relevance and quality remain separate.

After scoring, validate before joining by opaque ID. Report each prompt and all
poor/ambiguous outputs. Assess explicit Earth-motion claims, explanatory framing,
and sound reasoning separately. Base label agreement is not accuracy. Seeds are
not independent prompts; no population significance claims or automatic expansion.

## Artifacts and reproduction

All continuations: examples.md and generations.jsonl/csv. Paired text:
paired_comparisons.csv. Atomic checkpoints: conditions/. Review mapping:
condition_key.csv (private). Selection, consumption ledger, frozen plan/protocol,
source_manifest.json, verification.json and reconstruction/ preserve provenance.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_confirmation.py
python -B scripts/report_ablation_confirmation.py
```

Runner resumes compatible checkpoints. No generation beyond the frozen 72-condition
grid and no scoring or new judging is included in either command.
''')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
