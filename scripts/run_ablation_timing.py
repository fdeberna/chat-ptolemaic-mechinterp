"""Fixed early-adapter timing: validate first, then 48 new model.generate outputs."""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[name]='2'
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TOKENIZERS_PARALLELISM']='false'
import copy,csv,hashlib,importlib.metadata,json,random,resource,shutil,time,traceback
from pathlib import Path
import numpy as np
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,BitsAndBytesConfig,GenerationConfig
from peft import PeftModel
from ptolemaic_mechinterp.interventions.lora_ablation import adapter_state,validate_ablation_inventory
from ptolemaic_mechinterp.interventions.lora_timing import timed_early_adapters
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/adapter_ablation/l1_7_timing_followup'
BASE=ROOT/'results/adapter_ablation/l1_7_reserved_confirmation';EARLY=ROOT/'results/adapter_ablation/l1_7_only_followup'
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def atomic(p,d):
 t=p.with_suffix('.tmp');t.write_text(json.dumps(d,indent=2,sort_keys=True));t.replace(p)
def check(ok,reason):
 if not ok:raise ValueError(reason)
def main():
 assert os.environ.get('CUDA_LAUNCH_BLOCKING')=='1'
 for n in ['conditions','validation','reconstruction']:(OUT/n).mkdir(exist_ok=True)
 preset_path=ROOT/'configs/generation_reproduced_v1.json';preset=json.loads(preset_path.read_text());selection=json.loads((OUT/'prompt_selection.json').read_text())
 versions={p:importlib.metadata.version(p) for p in preset['versions']};check(versions==preset['versions'],'Library versions mismatch')
 gc=GenerationConfig.from_dict(copy.deepcopy(preset['generation_config']))
 samples={(p['prompt_id'],r['sample_id']):r for p in selection['prompts'] for r in p['samples']};assert len(samples)==24
 for (pid,s),r in samples.items():
  derived=int.from_bytes(hashlib.sha256(f'{r["seed"]}|{r["prompt_file"]}|{pid}|{s}'.encode()).digest()[:8],'big')%(2**31)
  check(derived==r['sample_seed'] and r['seed']==preset['seed_policy']['base_seed'],'Derived seed mismatch')
 references={};reference_paths={};reference_hashes={}
 for directory,conditions in [(BASE,['base','intact_lora','ablate_L1_7']),(EARLY,['only_L1_7'])]:
  prior=json.loads((directory/'experiment_config.json').read_text())
  check(prior['preset_sha256']==sha(preset_path),'Reference preset mismatch: '+str(directory))
  check(prior['selection']==selection,'Reference selection mismatch: '+str(directory))
  check(json.loads((directory/'effective_generation_config.json').read_text())==gc.to_dict(),'Reference effective generation config mismatch')
  for p in directory.rglob('*'):
   if p.is_file():reference_hashes[str(p)]=sha(p)
  records=[json.loads(x) for x in (directory/'generations.jsonl').read_text().splitlines()]
  check(len(records)==24*len(conditions),'Reference record count mismatch')
  for r in records:
   k=(r['condition'],r['prompt_id'],r['sample_id']);check(k not in references,'Duplicate reference')
   check(r['condition'] in conditions and (r['prompt_id'],r['sample_id']) in samples,'Unexpected reference coverage')
   sample=samples[r['prompt_id'],r['sample_id']]
   check(r['sample_seed']==sample['sample_seed'] and r['prompt_text']==sample['prompt'],'Reference prompt/seed mismatch: '+str(k))
   check(r['generation_config']==gc.to_dict(),'Reference decoding mismatch: '+str(k))
   check(r['disabled_saved_layers']==prior['conditions'][r['condition']],'Reference mask mismatch')
   p=directory/'conditions'/f"{r['condition_id']}.json";check(json.loads(p.read_text())==r,'Reference checkpoint mismatch')
   references[k]=r;reference_paths[k]=str(p)
 check(len(references)==96,'Reference coverage mismatch')
 source_paths=[Path(__file__),preset_path,OUT/'prompt_selection.json',OUT/'review_protocol.md',OUT/'review_schema.json',OUT/'timing_protocol.md',ROOT/'src/ptolemaic_mechinterp/interventions/lora_timing.py',ROOT/'src/ptolemaic_mechinterp/interventions/lora_ablation.py',BASE/'module_inventory.csv']
 sources={str(p):sha(p) for p in source_paths}
 config=dict(preset=preset,versions=versions,selection=selection,sources=sources,reference_hashes=reference_hashes,
  schedules={'prompt_only':[True,False],'decode_only':[False,True]},later_disabled_layers=list(range(8,29)),early_layers=list(range(1,8)),validation_pairs=[['astro_001',0],['questions_010',0]],exploratory_inspected_prompts=True)
 config['run_identifier']=hashlib.sha256(json.dumps(config,sort_keys=True).encode()).hexdigest()
 if (OUT/'experiment_config.json').exists():check(json.loads((OUT/'experiment_config.json').read_text())==config,'Incompatible resume/source hashes')
 atomic(OUT/'experiment_config.json',config);atomic(OUT/'effective_generation_config.json',gc.to_dict())
 for p in source_paths:shutil.copy2(p,OUT/'reconstruction'/p.name)
 shutil.copy2(BASE/'module_inventory.csv',OUT/'module_inventory.csv')
 atomic(OUT/'reference_compatibility.json',dict(records=96,primary_references=48,prompt_seed_config_compatible=True,reference_paths=[dict(condition=k[0],prompt_id=k[1],sample_id=k[2],path=p) for k,p in reference_paths.items()]))
 tick=time.perf_counter();session=str(time.time_ns());torch.set_num_threads(2);torch.set_num_interop_threads(2);assert torch.cuda.is_available();torch.cuda.reset_peak_memory_stats()
 def resources():return dict(elapsed_seconds=time.perf_counter()-tick,peak_allocated_bytes=torch.cuda.max_memory_allocated(),peak_reserved_bytes=torch.cuda.max_memory_reserved(),peak_host_ram_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024)
 try:
  adapter=Path(preset['adapter']);snapshot=Path.home()/f'.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots/{preset["revision"]}'
  for p in [adapter/'adapter_model.safetensors',adapter/'adapter_config.json',adapter/'tokenizer.json']:check(sha(p)==preset['source_hashes'][str(p)],'Adapter hash mismatch '+str(p))
  tokenizers={}
  for m,path in [('base',snapshot),('lora',adapter)]:
   tok=AutoTokenizer.from_pretrained(path,use_fast=True,local_files_only=True)
   if tok.pad_token is None:tok.pad_token=tok.eos_token
   assert tok.eos_token_id==tok.pad_token_id==151643;tokenizers[m]=tok
  for k,r in references.items():check(tokenizers[r['model']](r['prompt_text'])['input_ids']==r['input_ids'],'Reference tokenizer mismatch: '+str(k))
  quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type='nf4',bnb_4bit_use_double_quant=True,bnb_4bit_compute_dtype=torch.float16)
  model=AutoModelForCausalLM.from_pretrained(snapshot,local_files_only=True,torch_dtype=torch.float16,quantization_config=quant,device_map={'':0},attn_implementation='sdpa',low_cpu_mem_usage=True)
  model=PeftModel.from_pretrained(model,adapter,is_trainable=False,local_files_only=True);model.eval()
  for p in model.parameters():p.requires_grad_(False)
  assert {str(p.device) for p in model.parameters()}=={'cuda:0'}
  inventory=list(csv.DictReader((OUT/'module_inventory.csv').open()))
  for row in inventory:assert int(row['block_index'])==int(row['saved_layer'])-1
  modules=validate_ablation_inventory(model,inventory);initial=adapter_state(model,modules)
  atomic(OUT/'runtime_inventory.json',dict(initial=initial,early_modules=[n for n in modules if int(n.split('.layers.')[1].split('.')[0])<7],later_modules=[n for n in modules if int(n.split('.layers.')[1].split('.')[0])>=7]))
  # Exercise hook and controller cleanup on exception without an extra model forward.
  class CleanupCheck(Exception):pass
  try:
   with timed_early_adapters(model,inventory,'prompt_only',1):raise CleanupCheck()
  except CleanupCheck:pass
  assert adapter_state(model,modules)==initial
  @torch.inference_mode()
  def run(schedule,pid,s,validation=False):
   sample=samples[pid,s];tok=tokenizers['lora'];identity=dict(run_identifier=config['run_identifier'],condition=schedule,prompt_id=pid,sample_id=s)
   cid=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()[:24];path=OUT/('validation' if validation else 'conditions')/f'{cid}.json'
   if path.exists():
    r=json.loads(path.read_text());assert all(r[k]==v for k,v in identity.items());assert r['sample_seed']==sample['sample_seed'] and r['generation_config']==gc.to_dict();return r
   encoded={k:v.to('cuda:0') for k,v in tok(sample['prompt'],return_tensors='pt').items()}
   random.seed(sample['sample_seed']);np.random.seed(sample['sample_seed']);torch.manual_seed(sample['sample_seed']);torch.cuda.manual_seed_all(sample['sample_seed'])
   torch.cuda.synchronize();start=time.perf_counter()
   with timed_early_adapters(model,inventory,schedule,encoded['input_ids'].shape[1]) as trace:
    output=model.generate(**encoded,generation_config=copy.deepcopy(gc),return_dict_in_generate=True,output_logits=False,output_scores=False,logits_to_keep=1)
   torch.cuda.synchronize();seconds=time.perf_counter()-start;tokens=output.sequences[0,encoded['input_ids'].shape[1]:].tolist();del output
   assert len(trace['trace'])==len(tokens) and trace['restored']
   assert [t['input_token_id'] for t in trace['trace'][1:]]==tokens[:-1]
   trace['first_answer_token']=tokens[0];trace['decode_forwards']=len(tokens)-1;trace['switch_boundary_reached']=len(tokens)>1
   r=dict(**identity,condition_id=cid,model='lora',sample_seed=sample['sample_seed'],prompt_text=sample['prompt'],input_ids=encoded['input_ids'][0].tolist(),generated_token_ids=tokens,continuation=tok.decode(tokens,skip_special_tokens=True),generated_tokens=len(tokens),stopping_reason='eos' if tokens[-1]==tok.eos_token_id else 'max_new_tokens',generation_config=gc.to_dict(),phase_metadata=trace,runtime_seconds=seconds,resources=resources())
   atomic(path,r);print(f"SAVED {'validation' if validation else str(len(list((OUT/'conditions').glob('*.json'))))+'/48'} {schedule} {pid} sample{s} seconds={seconds:.1f}",flush=True);return r
  checks=[]
  for pid,s in config['validation_pairs']:
   constants={}
   for schedule,reference in [('constant_off','base'),('constant_on','only_L1_7')]:
    r=run(schedule,pid,s,True);ref=references[reference,pid,s]
    check(r['generated_token_ids']==ref['generated_token_ids'],f'Constant schedule tokens differ: {schedule}/{pid}/{s}')
    constants[schedule]=r;checks.append(dict(prompt_id=pid,sample_id=s,check=schedule+'_tokens',passed=True,tokens=len(r['generated_token_ids'])))
   for schedule,constant in [('prompt_only','constant_on'),('decode_only','constant_off')]:
    r=run(schedule,pid,s);ref=constants[constant]
    check(r['phase_metadata']['first_logit_sha256']==ref['phase_metadata']['first_logit_sha256'],'Prefill logits mismatch '+schedule)
    check(r['generated_token_ids'][0]==ref['generated_token_ids'][0],'First sampled token mismatch '+schedule)
    checks.append(dict(prompt_id=pid,sample_id=s,check=schedule+'_prefill_logits_and_first_token',passed=True))
  atomic(OUT/'validation_results.json',dict(passed=True,checks=checks,exception_cleanup_passed=True,boundary_cache_mask_rng_assertions=True))
  print('VALIDATION PASSED; completing fixed grid',flush=True)
  for schedule in config['schedules']:
   for pid in selection['selected_prompt_ids']:
    for s in [0,1,2]:run(schedule,pid,s)
  for path,digest in reference_hashes.items():check(sha(Path(path))==digest,'Reference changed '+path)
  assert adapter_state(model,modules)==initial
  print('GENERATION COMPLETE: 48 new conditions',flush=True)
 except Exception as error:
  atomic(OUT/f'failure_{session}.json',dict(error=repr(error),traceback=traceback.format_exc(),resources=resources()));raise
 finally:
  atomic(OUT/f'resources_{session}.json',dict(gpu=torch.cuda.get_device_name(0),**resources()))
if __name__=='__main__':main()
