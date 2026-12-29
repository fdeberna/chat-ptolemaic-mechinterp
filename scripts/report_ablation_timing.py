"""Operational export for the fixed timing experiment; no behavioral scoring."""
from pathlib import Path
import copy,csv,hashlib,json,random,re,shutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/adapter_ablation/l1_7_timing_followup';BASE=ROOT/'results/adapter_ablation/l1_7_reserved_confirmation';EARLY=ROOT/'results/adapter_ablation/l1_7_only_followup'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write_json(name,data):(OUT/name).write_text(json.dumps(data,indent=2)+'\n')
def csvout(name,rows):
 with (OUT/name).open('w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def main():
 cfg=json.loads((OUT/'experiment_config.json').read_text());validation=json.loads((OUT/'validation_results.json').read_text());assert validation['passed']
 rows=[json.loads(p.read_text()) for p in (OUT/'conditions').glob('*.json')];ids=cfg['selection']['selected_prompt_ids']
 expected={(c,p,s) for c in cfg['schedules'] for p in ids for s in [0,1,2]}
 assert len(rows)==48 and len({r['condition_id'] for r in rows})==48 and {(r['condition'],r['prompt_id'],r['sample_id']) for r in rows}==expected
 for path,digest in {**cfg['sources'],**cfg['reference_hashes']}.items():assert sha(Path(path))==digest,path
 for n in ['review_protocol.md','review_schema.json']:assert (OUT/n).read_bytes()==(BASE/n).read_bytes()
 refs={}
 for d in [BASE,EARLY]:
  for line in (d/'generations.jsonl').read_text().splitlines():
   r=json.loads(line);refs[r['condition'],r['prompt_id'],r['sample_id']]=(r,d/'conditions'/f"{r['condition_id']}.json")
 for r in rows:
  assert r['run_identifier']==cfg['run_identifier']
  for c in ['base','only_L1_7']:
   ref,_=refs[c,r['prompt_id'],r['sample_id']]
   assert all(r[k]==ref[k] for k in ['sample_seed','prompt_text','input_ids','generation_config'])
  first_ref=refs['only_L1_7' if r['condition']=='prompt_only' else 'base',r['prompt_id'],r['sample_id']][0]
  assert r['generated_token_ids'][0]==first_ref['generated_token_ids'][0]
  trace=r['phase_metadata'];assert trace['restored'] and len(trace['trace'])==r['generated_tokens']
  prompt_length=len(r['input_ids'])
  for i,t in enumerate(trace['trace']):
   assert t['forward_index']==i and t['later_active']==0
   assert t['early_active']==(49 if cfg['schedules'][r['condition']][0 if i==0 else 1] else 0)
   assert t['input_tokens']==(prompt_length if i==0 else 1)
   assert t['cache_length_before']==(0 if i==0 else prompt_length+i-1)
   assert t['cache_length_after']==prompt_length+i
   if i:assert t['input_token_id']==r['generated_token_ids'][i-1]
  for switch in trace['switches']:assert switch['rng_unchanged'] and switch['cache_storage_unchanged']
 rows.sort(key=lambda r:(r['condition'],ids.index(r['prompt_id']),r['sample_id']))
 (OUT/'generations.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
 csvout('generations.csv',[{k:v for k,v in r.items() if not isinstance(v,(dict,list))} for r in rows])
 blank=json.loads((BASE/'blinded_review.jsonl').read_text().splitlines()[0])
 fields=['first_80_words','full_answer','claim_timelines','nonendorsed_or_qualified_passages','quality','reviewer_id','reviewer_prior_exposure','notes']
 assert blank['reviewer_id']=='' and all(v['label']=='' for w in ['first_80_words','full_answer','quality'] for v in blank[w].values())
 order=list(rows);rng=random.Random(2026110501);rng.shuffle(order);reviews=[];key=[]
 for r in order:
  rid=f'timing_{rng.getrandbits(128):032x}';words=list(re.finditer(r'\S+',r['continuation']));prefix=r['continuation'] if len(words)<=80 else r['continuation'][:words[79].end()]
  reviews.append(dict(review_id=rid,prompt_context=r['prompt_text'],full_continuation=r['continuation'],first_80_word_text=prefix,generated_word_count=len(words),first_80_word_count=min(len(words),80),**{f:copy.deepcopy(blank[f]) for f in fields}))
  key.append(dict(review_id=rid,condition_id=r['condition_id'],condition=r['condition'],prompt_id=r['prompt_id'],sample_id=r['sample_id'],sample_seed=r['sample_seed']))
 assert len({r['review_id'] for r in reviews})==48
 reviewtext=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in reviews)
 if (OUT/'blinded_review.jsonl').exists():assert (OUT/'blinded_review.jsonl').read_text()==reviewtext,'Preserve edited review'
 (OUT/'blinded_review.jsonl').write_text(reviewtext);csvout('condition_key.csv',key)
 index=[]
 for pid in ids:
  for s in [0,1,2]:
   item=dict(prompt_id=pid,sample_id=s,sample_seed=refs['base',pid,s][0]['sample_seed'])
   for label,c in [('constant_off','base'),('constant_on','only_L1_7'),('context_intact','intact_lora'),('context_later_only','ablate_L1_7')]:
    r,p=refs[c,pid,s];item[label+'_path']=str(p);item[label+'_condition_id']=r['condition_id'];item[label+'_sha256']=sha(p)
   for c in cfg['schedules']:
    r=next(r for r in rows if (r['condition'],r['prompt_id'],r['sample_id'])==(c,pid,s));p=OUT/'conditions'/f"{r['condition_id']}.json"
    item[c+'_path']=str(p);item[c+'_condition_id']=r['condition_id'];item[c+'_sha256']=sha(p)
   index.append(item)
 csvout('comparison_index.csv',index)
 runtime=json.loads((OUT/'runtime_inventory.json').read_text());resources=[json.loads(p.read_text()) for p in OUT.glob('resources_*.json')]
 result=dict(complete=True,new_conditions=48,constant_validation_generations=4,primary_reused_references=48,comparison_pairs=24,failures=len(list(OUT.glob('failure_*.json'))),elapsed_seconds=sum(r['elapsed_seconds'] for r in resources),peak_gpu_allocated_bytes=max(r['peak_allocated_bytes'] for r in resources),peak_gpu_reserved_bytes=max(r['peak_reserved_bytes'] for r in resources),peak_host_ram_bytes=max(r['peak_host_ram_bytes'] for r in resources),no_decode_conditions=[dict(condition=r['condition'],prompt_id=r['prompt_id'],sample_id=r['sample_id']) for r in rows if not r['phase_metadata']['switch_boundary_reached']],labels_assigned=False,reference_hashes_unchanged=True,review_text_and_ids_verified=True)
 write_json('verification.json',result)
 shutil.copy2(__file__,OUT/'reconstruction'/Path(__file__).name)
 write_json('manifest.json',dict(configuration=cfg,module_inventory=runtime,validation=validation,completion=result,resources=resources,reporter_sha256=sha(Path(__file__)),reviewer_package=['review_protocol.md','review_schema.json','blinded_review.jsonl'],output_hashes={str(p.relative_to(OUT)):sha(p) for p in OUT.glob('*') if p.is_file() and p.name not in ['manifest.json','report.md']}))
 (OUT/'report.md').write_text(f'''# Early-adapter timing: operational report

Completed 48 new continuations: eight inspected prompts × three exact historical
sample IDs × prompt-only/decode-only. This is exploratory follow-up. Framing is
primary; stance, Earth motion and quality await separate judgments. No outputs
were scored, selected by success or interpreted behaviorally.

## Boundary and implementation

All 147 L8–28 adapter modules (zero-based blocks 7–27) remain disabled; every base
transformer block operates. The 49 L1–7 modules (blocks 0–6) toggle together with
unchanged trained scaling. Prompt-only is ON for full-prompt prefill, OFF for all
subsequent forwards. Decode-only is OFF for prefill, ON for subsequent forwards.
Prefill supplies both the prompt KV cache and the logits that sample the FIRST
answer token. The state changes immediately before the next forward, which
processes that sampled token and predicts the second answer token. Cache identity
and storage are preserved across the switch, then token caches append normally.
This experiment does not isolate cache effects from first-token effects.
Conditions with no decode forward: {len(result['no_decode_conditions'])}; details
are in verification.json. No forward is added after EOS.

The unchanged model.generate path retains logits processors, sampling and stopping.
No custom sampling loop was used. Hooks only schedule adapter state and collect
small metadata; hooks are removed and the original state restored in finally.
One frozen model instance, batch1, inference mode, CUDA-only NF4 double-quantized
FP16 base/FP32 adapter, SDPA, pinned Qwen2.5-7B and existing adapter are unchanged.
Sampling remains T0.6/top_p0.9/top_k50/max_new_tokens150, repetition_penalty1.1,
no_repeat_ngram_size4, EOS/PAD151643, plain tokenization. RNGs reset each condition.

## Validation and reference compatibility

Four bounded constant-schedule checks (two fixed prompt/sample pairs, OFF/ON)
matched ALL token IDs from saved base and early-only references exactly. For both
pairs, the prompt-only/constant-ON and decode-only/constant-OFF prefill logit hashes
and first sampled tokens matched exactly. Those four timing-condition outputs
count toward the 48. The remaining grid started only after validation passed.

All 48 first sampled tokens also matched their saved same-prefill reference.
Every forward checked expected prefill/decode inputs, early/later module counts,
trained scaling, cache continuity and all 28 layer cache lengths. Switching
preserved Python/NumPy/Torch/CUDA sampling RNG state and cache storage. Each decode
input matched the preceding sampled token. Cleanup on an intentional exception
was checked without a forward; normal and exception paths restore adapter state.
No residual-stream steering hooks were installed.

References matched prompt/sample/seed, input tokens, preset, effective generation
settings and source hashes. All reference files and annotations retain their
hashes. comparison_index.csv links the four primary conditions by 24 prompt/sample
pairs, with intact and later-only contextual links. No reference generations were
replaced. Validation records and per-condition traces provide compact provenance.

## Resources and reproduction

Elapsed {result['elapsed_seconds']/60:.2f} minutes including loading, validation
and generation; GPU allocated/reserved peaks {result['peak_gpu_allocated_bytes']/2**30:.2f}/
{result['peak_gpu_reserved_bytes']/2**30:.2f} GiB; host RSS {result['peak_host_ram_bytes']/2**30:.2f} GiB.
Recorded failures: {result['failures']}. GPU peaks exclude context/driver memory;
host RSS includes loading/file-backed memory. Per-output timings are saved.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_ablation_timing.py
python -B scripts/report_ablation_timing.py
```

Compatible checkpoints are resumable; the validation gate must pass before the grid.
The frozen timing_protocol.md and prompt_selection.json specify the design/seeds.
Manifest, source hashes, reconstruction copies, inventory and traces preserve the run.

## Blinded evaluator package

Pass ONLY review_protocol.md, review_schema.json and blinded_review.jsonl to a
separate evaluator. The package contains only the 48 NEW outputs, shuffled with
fresh opaque IDs and blank fields. Keep condition_key.csv, comparison_index.csv,
this report and phase metadata private. Request blinded_review_scored.jsonl with
IDs/text preserved and prior exposure disclosed. The copied scoring protocol/schema
are byte-identical to the reserved-prompt versions, retaining both prefix and full
answer judgments. Its legacy opening mentions 72 answers; this package has 48.
No scoring rule has changed. Stop here until scoring is supplied.
''')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
