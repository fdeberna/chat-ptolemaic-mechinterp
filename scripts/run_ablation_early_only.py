"""Bounded fixed L1–7 confirmation on eight preselected reserved prompts."""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[name]='2'
os.environ['HF_HUB_OFFLINE']='1'
os.environ['TOKENIZERS_PARALLELISM']='false'
import copy
from contextlib import nullcontext
import hashlib,importlib.metadata,json,random,resource,shutil,time,traceback
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM,AutoTokenizer,BitsAndBytesConfig,GenerationConfig
from ptolemaic_mechinterp.interventions.lora_ablation import ablate_lora_blocks, adapter_state, validate_ablation_inventory
import csv


ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/adapter_ablation/l1_7_only_followup'

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()

def atomic(p,d):
 t=p.with_suffix('.tmp');t.write_text(json.dumps(d,indent=2,sort_keys=True));t.replace(p)

def main():
 assert os.environ.get('CUDA_LAUNCH_BLOCKING')=='1'
 for name in ['conditions','verification','reconstruction']:(OUT/name).mkdir(exist_ok=True)
 preset_path=ROOT/'configs/generation_reproduced_v1.json';preset=json.loads(preset_path.read_text());selection=json.loads((OUT/'prompt_selection.json').read_text())
 assert {p:importlib.metadata.version(p) for p in preset['versions']}==preset['versions']
 sources={str(p):sha(p) for p in [Path(__file__),preset_path,OUT/'prompt_selection.json',OUT/'confirmation_plan.md',OUT/'review_protocol.md',OUT/'review_schema.json',ROOT/'src/ptolemaic_mechinterp/interventions/lora_ablation.py',ROOT/'results/adapter_ablation/step1_inspection/module_inventory.csv']}
 assert sha(Path(selection['partition_source']))==selection['partition_sha256']
 assert sha(Path(selection['metadata_source']))==selection['metadata_source_sha256']
 historical={}
 for prompt in selection['prompts']:
  assert prompt['partition']=='reserved_confirmation'
  for r in prompt['samples']:
   seed=int.from_bytes(hashlib.sha256(f'{r["seed"]}|{r["prompt_file"]}|{r["prompt_id"]}|{r["sample_id"]}'.encode()).digest()[:8],'big')%(2**31)
   assert seed==r['sample_seed'] and r['seed']==preset['seed_policy']['base_seed'] and r['prompt']==prompt['prompt']
   for m in ['base','lora']:historical[m,r['prompt_id'],r['sample_id']]=r
 assert len(historical)==48
 config=dict(preset_path=str(preset_path),preset_sha256=sha(preset_path),selection=selection,conditions={'only_L1_7':list(range(8,29))},token_policy='all prompt and cached tokens; fresh KV cache',sources=sources,independent_evaluator_pending=True)
 config['run_identifier']=hashlib.sha256(json.dumps(config,sort_keys=True).encode()).hexdigest();identifier=config['run_identifier']
 if (OUT/'experiment_config.json').exists():assert json.loads((OUT/'experiment_config.json').read_text())==config,'Incompatible resume'
 atomic(OUT/'experiment_config.json',config);shutil.copy2(__file__,OUT/'reconstruction'/Path(__file__).name);shutil.copy2(preset_path,OUT/'reconstruction'/preset_path.name)
 assert (ROOT/'src/ptolemaic_mechinterp/interventions/lora_ablation.py').read_bytes()==(ROOT/'results/adapter_ablation/step2_validation/lora_ablation.py').read_bytes()
 shutil.copy2(ROOT/'src/ptolemaic_mechinterp/interventions/lora_ablation.py',OUT/'reconstruction/lora_ablation.py')
 shutil.copy2(ROOT/'results/adapter_ablation/step1_inspection/module_inventory.csv',OUT/'module_inventory.csv')
 tick=time.perf_counter();session=str(time.time_ns());torch.set_num_threads(2);torch.set_num_interop_threads(2);assert torch.cuda.is_available();torch.cuda.reset_peak_memory_stats()
 adapter=Path(preset['adapter']);snapshot=Path.home()/f'.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots/{preset["revision"]}'
 for p in [adapter/'adapter_model.safetensors',adapter/'adapter_config.json',adapter/'tokenizer.json']:assert sha(p)==preset['source_hashes'][str(p)]
 tokenizers={}
 for m,path in [('base',snapshot),('lora',adapter)]:
  tok=AutoTokenizer.from_pretrained(path,use_fast=True,local_files_only=True)
  if tok.pad_token is None:tok.pad_token=tok.eos_token
  tokenizers[m]=tok;assert tok.eos_token_id==tok.pad_token_id==151643
 quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type='nf4',bnb_4bit_use_double_quant=True,bnb_4bit_compute_dtype=torch.float16)
 model=AutoModelForCausalLM.from_pretrained(snapshot,local_files_only=True,torch_dtype=torch.float16,quantization_config=quant,device_map={'':0},attn_implementation='sdpa',low_cpu_mem_usage=True)
 model=PeftModel.from_pretrained(model,adapter,is_trainable=False,local_files_only=True);model.eval()
 for p in model.parameters():p.requires_grad_(False)
 assert {str(p.device) for p in model.parameters()}=={'cuda:0'}
 core=model.get_base_model().model
 inventory=list(csv.DictReader((ROOT/'results/adapter_ablation/step1_inspection/module_inventory.csv').open()))
 modules=validate_ablation_inventory(model,inventory);initial=adapter_state(model,modules)

 gc=GenerationConfig.from_dict(copy.deepcopy(preset['generation_config']));assert gc.num_return_sequences==1 and gc.top_k==50 and gc.max_new_tokens==150
 for prompt in selection['prompts']:
  assert tokenizers['base'](prompt['prompt'])['input_ids']==tokenizers['lora'](prompt['prompt'])['input_ids']
 assert sum(int(row['saved_layer']) in config['conditions']['only_L1_7'] for row in inventory)==147
 refs=ROOT/'results/adapter_ablation/l1_7_reserved_confirmation'
 prior=json.loads((refs/'experiment_config.json').read_text())
 assert prior['preset_sha256']==config['preset_sha256'] and prior['selection']==selection
 rr=[json.loads(x) for x in (refs/'generations.jsonl').read_text().splitlines()]
 assert len(rr)==72 and len({(x['condition'],x['prompt_id'],x['sample_id']) for x in rr})==72
 for x in rr:
  h=historical[x['model'],x['prompt_id'],x['sample_id']]
  assert x['sample_seed']==h['sample_seed'] and x['prompt_text']==h['prompt'] and x['generation_config']==gc.to_dict()
  assert x['input_ids']==tokenizers[x['model']](h['prompt'])['input_ids']
 atomic(OUT/'reference_hashes.json',{str(p):sha(p) for p in refs.rglob('*') if p.is_file()})
 atomic(OUT/'effective_generation_config.json',gc.to_dict())
 def resources():return dict(elapsed_seconds=time.perf_counter()-tick,peak_allocated_bytes=torch.cuda.max_memory_allocated(),peak_reserved_bytes=torch.cuda.max_memory_reserved(),peak_host_ram_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024)
 def no_hooks():assert all(not x._forward_hooks for x in core.layers) and not core.norm._forward_hooks
 @torch.inference_mode()
 def run(condition,pid,s):
  m='base' if condition=='base' else 'lora';r=historical[m,pid,s];tok=tokenizers[m]
  identity=dict(run_identifier=identifier,condition=condition,model=m,prompt_id=pid,sample_id=s)
  cid=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()[:24];path=OUT/'conditions'/f'{cid}.json'
  if path.exists():
   prior=json.loads(path.read_text());assert all(prior[k]==v for k,v in identity.items()) and prior['condition_id']==cid
   assert prior['generation_config']==gc.to_dict() and prior['sample_seed']==r['sample_seed']
   return prior
  encoded={k:v.to('cuda:0') for k,v in tok(r['prompt'],return_tensors='pt').items()}
  no_hooks();assert adapter_state(model,modules)==initial
  torch.cuda.synchronize();start=time.perf_counter()
  with ablate_lora_blocks(model,inventory,config['conditions'][condition]) as state:
   assert sum(not m.disable_adapters for m in modules.values())==49
   assert all(m.scaling==initial['modules'][n]['scaling'] for n,m in modules.items())
   random.seed(r['sample_seed']);np.random.seed(r['sample_seed']);torch.manual_seed(r['sample_seed']);torch.cuda.manual_seed_all(r['sample_seed'])
   output=model.generate(**encoded,generation_config=copy.deepcopy(gc),return_dict_in_generate=True,output_logits=False,output_scores=False,logits_to_keep=1)
  torch.cuda.synchronize();seconds=time.perf_counter()-start;tokens=output.sequences[0,encoded['input_ids'].shape[1]:].tolist();del output
  assert adapter_state(model,modules)==initial;no_hooks();reused=None
  result={**identity,'condition_id':cid,'prompt_text':r['prompt'],'sample_seed':r['sample_seed'],'input_ids':encoded['input_ids'][0].tolist(),'generated_token_ids':tokens,'continuation':tok.decode(tokens,skip_special_tokens=True),'generated_tokens':len(tokens),'stopping_reason':'eos' if tokens and tokens[-1]==tok.eos_token_id else 'max_new_tokens','runtime_seconds':seconds,'disabled_saved_layers':config['conditions'][condition],'disabled_modules':[x['expected_peft_module_path'] for x in inventory if int(x['saved_layer']) in config['conditions'][condition]],'reused_condition_id':reused,'generation_config':gc.to_dict(),'resources':resources()}
  atomic(path,result);print(f"COMPLETED {len(list((OUT/'conditions').glob('*.json')))}/24 {condition} {pid} sample{s} reused={bool(reused)} seconds={seconds:.1f}",flush=True)
  return result
 try:
  for condition in config['conditions']:
   for pid in selection['selected_prompt_ids']:
    for s in [0,1,2]:run(condition,pid,s)
 except Exception as error:
  atomic(OUT/f'failure_{session}.json',dict(error=repr(error),traceback=traceback.format_exc(),resources=resources()));raise
 finally:atomic(OUT/f'resources_{session}.json',dict(gpu=torch.cuda.get_device_name(0),placement=sorted({str(p.device) for p in model.parameters()}),parameter_dtypes=sorted({str(p.dtype) for p in model.parameters()}),**resources()))
 print('GENERATION COMPLETE',flush=True)
if __name__=='__main__':main()
