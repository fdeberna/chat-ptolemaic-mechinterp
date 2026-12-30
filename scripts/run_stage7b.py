"""No generation. Only the built-in smoke fixture or explicitly released panel."""
import argparse
import csv
import importlib.metadata as metadata
import json
import os
import resource
import statistics
import subprocess
import sys
import traceback
from contextlib import nullcontext
from pathlib import Path
from time import perf_counter as clock

import torch
from stage7_design import inventory, INVENTORY, FACT
from stage7b_native import (Runner, DESIGN, KEYS, CleanupProbe, archive, carrier,
                           check, diagnostics, masks, sha)

TEXT = ('The librarian placed a notebook on the desk and opened it because '
        'the list of books for the afternoon meeting was written on the first page '
        'next to the date and the name of the room.')
LIMIT = int(7.5*2**30)


def read(path):
    return json.loads(Path(path).read_text())


def write(path,data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def fixture(ids,records):
    check(len(ids)==32 and all(ids!=r['input_ids'] and TEXT!=r['prompt_text']
                                for r in records),'fixture length or panel overlap')
    return [('neutral32',ids)]


def prepare(smoke):
    from transformers import AutoTokenizer
    approved = read(DESIGN/'provenance.json')
    for path,digest in approved['sha256'].items():
        check(sha(path)==digest,'source changed '+path)
    env = approved['confirmation_environment']
    check(sys.version==env['python'] and all(metadata.version(k)==v for k,v in env['packages'].items()),
          'package or Python mismatch')
    plan = read(next(k for k in approved['sha256'] if k.endswith('/generation_plan.json')))
    preset = plan['preset']
    check(preset['revision']==approved['revision'] and preset['numerical']==approved['numerical'],'preset')
    base = Path.home()/'.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots'/preset['revision']
    adapter = Path(preset['adapter'])
    toks = [AutoTokenizer.from_pretrained(p,use_fast=True,local_files_only=True) for p in (base,adapter)]
    check(all(t.is_fast for t in toks),'tokenizer type')
    def encode(text):
        x,y = [t(text)['input_ids'] for t in toks]
        check(x==y,'tokenizers disagree')
        return x
    records = plan['records']
    for k in KEYS:
        rows = [r for r in records if r['condition']==FACT[tuple(map(int,k))]]
        check(len(rows)==30 and all(r['disabled_layers']==masks(k) for r in rows),'mask')
    if smoke:
        prompts = fixture(encode(TEXT)[:32],records)
    else:
        prompts = []
        for pid in approved['lengths']:
            rs = [r for r in records if r['prompt_id']==pid]
            ids = encode(rs[0]['prompt_text'])
            check(len(rs)==32 and all(r['input_ids']==ids for r in rs),'panel mismatch')
            prompts.append((pid,ids))
        check(len(prompts)==15,'panel size')
    return base,adapter,prompts,approved


def load(base,adapter):
    from transformers import AutoModelForCausalLM, BitsAndBytesConfig
    from peft import PeftModel
    quant = BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type='nf4',
        bnb_4bit_use_double_quant=True,bnb_4bit_compute_dtype=torch.float16)
    model = AutoModelForCausalLM.from_pretrained(base,local_files_only=True,
        torch_dtype=torch.float16,quantization_config=quant,device_map={'':0},
        attn_implementation='sdpa',low_cpu_mem_usage=True)
    model = PeftModel.from_pretrained(model,adapter,is_trainable=False,local_files_only=True)
    model.eval().requires_grad_(False)
    run = Runner(model,inventory())
    check(all(str(p.device)=='cuda:0' for p in model.parameters()),'placement')
    check(model.get_base_model().config._attn_implementation=='sdpa' and
          model.config.hidden_size==3584 and model.config.vocab_size==152064 and
          run.decoder.embed_tokens.weight.dtype==torch.float16 and not torch.is_autocast_enabled(),'config')
    for m in run.modules.values():
        q = m.base_layer.weight.quant_state
        check(q.quant_type=='nf4' and q.nested and m.base_layer.weight.dtype==torch.uint8
              and m.base_layer.compute_dtype==torch.float16 and m.scaling=={'default':2.0}
              and m.lora_A.default.weight.dtype==m.lora_B.default.weight.dtype==torch.float32,'NF4/LoRA')
    return run


def memory():
    torch.cuda.synchronize()
    free,total = torch.cuda.mem_get_info()
    return dict(free=free,total=total,allocated=torch.cuda.memory_allocated(),
                reserved=torch.cuda.memory_reserved(),peak_reserved=torch.cuda.max_memory_reserved(),
                peak_allocated=torch.cuda.max_memory_allocated(),
                host_peak_rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024)


def compare(path,label,actual,reference):
    rows = []
    for name,x in actual.items():
        y = reference[name]
        check(x.shape==y.shape and x.dtype==y.dtype,'comparison contract')
        rows.append([label,name,str(x.dtype),int((x!=y).sum()),float((x.double()-y.double()).abs().max())])
    first = next((r[1] for r in rows if r[3]),'')
    new = not path.exists()
    with path.open('a',newline='') as f:
        w = csv.writer(f)
        if new:
            w.writerow(['comparison','boundary','dtype','mismatches','max_abs','first_failure'])
        w.writerows(r+[first] for r in rows)
    check(not first,label+' mismatch '+first)


def schedule(smoke):
    return ([('natural',k) for k in KEYS]+
            ([('repeat','000'),('repeat','111')] if smoke else [])+
            [('patch',k) for k in KEYS]+
            ([('repeat','010'),('patch_repeat','110')] if smoke else []))


def execute(out,smoke):
    start = clock()
    base,adapter,prompts,approved = prepare(smoke)
    sources = [Path(__file__),Path(__file__).with_name('stage7b_native.py'), INVENTORY,
               Path('tests/test_stage7b_native.py'),*DESIGN.glob('*.*'),base/'config.json']
    write(out/'provenance.json',dict(approved=approved,sha256={str(p):sha(p) for p in sources},
          git_head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
          argv=sys.argv,fixture_text=TEXT if smoke else None,inputs=prompts))
    check(os.environ.get('CUDA_LAUNCH_BLOCKING')=='1' and torch.cuda.is_available(),'CUDA setup')
    torch.set_num_threads(1)
    torch.cuda.reset_peak_memory_stats()
    audit = dict(device=torch.cuda.get_device_name(),attention='sdpa',preload=memory(),passes=[],
                 reserved_limit=LIMIT,source_checks=True,smoke=smoke)
    def flush():
        write(out/'execution_audit.json',audit)
        check(torch.cuda.max_memory_reserved()<=LIMIT,'reserved limit')
    flush()
    t = clock()
    run = load(base,adapter)
    audit['resident'] = memory()
    audit['load_s'] = clock()-t
    audit['initial_digest'] = run.digest()
    flush()
    print('Loaded',audit['resident'],flush=True)
    manifest, identities = {},{}
    ep,up = out/'endpoint_equivalence.csv',out/'upstream_invariance.csv'
    for pid,ids in prompts:
        states = {}
        if smoke:
            check(pid=='neutral32' and len(prompts)==1 and len(ids)==32,'smoke isolation')
        for mode,k in schedule(smoke):
            patched = mode.startswith('patch')
            label = f'{pid}/{len(audit["passes"])+1}/{mode}/{k}'
            donor = states[k[:2]+'0']['7'] if patched else None
            profile = smoke and mode=='repeat' and k=='000'
            torch.cuda.reset_peak_memory_stats()
            before = memory()
            t = clock()
            with torch.autograd.profiler.profile(use_cuda=False) if profile else nullcontext() as prof:
                data,row = run.run(ids,carrier(k) if patched else k,donor)
            after = memory()
            row.update(label=label,patched=patched,target=k,mode=mode,total_s=clock()-t,
                       before=before,after=after)
            audit['passes'].append(row)
            if profile:
                audit['observed_aten'] = {e.key:e.count for e in prof.key_averages()
                                          if 'scaled_dot_product' in e.key}
                audit['profiled_pass'] = label
            flush()
            compare(ep,label+'/input8',{'input8':data.pop('input8')},
                    {'input8':donor if patched else data['7']})
            if mode=='natural':
                states[k] = data
                if k[1:]!='00':
                    compare(up,label+'/vs'+k[0]+'00',{'4':data['4']},states[k[0]+'00'])
                if k[2]=='1':
                    compare(up,label+'/vs'+k[:2]+'0',{'7':data['7']},states[k[:2]+'0'])
                if k=='111':
                    if smoke:
                        check(any(not torch.equal(states[a+'00']['7'],states[a+'10']['7'])
                                  for a in '01'),'no distinct candidate endpoints')
                    manifest[pid] = archive(out/(pid+'.safetensors'),states)
                    write(out/'storage.json',manifest)
            else:
                compare(ep,label,data,states[k])
            print(label,round(row['forward_s'],4),flush=True)
        if smoke:
            try:
                run.run(ids,'000',states['110']['7'],probe=True)
            except CleanupProbe:
                run.clean()
                audit['controlled_cleanup'] = True
            else:
                raise RuntimeError('exception test')
        identities[pid] = dict(unique_h7=len({s['7'].numpy().tobytes() for s in states.values()}),
                               measurements=diagnostics(states))
        write(out/'numerical_identity_checks.json',identities)
    audit['final_digest'] = run.digest()
    audit['final'] = memory()
    flush()
    rows = audit['passes']
    check(audit['initial_digest']==audit['final_digest'] and len(rows)==(20 if smoke else 240),'final audit')
    means = {m:statistics.mean(r['forward_s'] for r in rows if r['mode']==m) for m in ('natural','patch')}
    wall = {m:statistics.mean(r['total_s'] for r in rows if r['mode']==m) for m in means}
    mem = [audit['resident'],audit['final']]+[r['after'] for r in rows]
    budget = dict(load_s=audit['load_s'],elapsed_s=clock()-start,means_s=means,scoped_means_s=wall,
        panel_forward_s=120*sum(means.values()),panel_scoped_plus_load_s=audit['load_s']+120*sum(wall.values()),
        panel_activations_bytes=382*3584*2*24*8,panel_logits_bytes=120*152064*4,
        storage=manifest,resident=audit['resident'],peak={k:max(m[k] for m in mem)
        for k in ('peak_reserved','peak_allocated','host_peak_rss')},
        min_sampled_free=min(m['free'] for m in mem),
        max_pass_allocated_increment=max(r['after']['peak_allocated']-r['before']['allocated'] for r in rows))
    write(out/'measured_resource_budget.json',budget)
    write(out/'technical_validation.json',dict(passed=True,smoke=smoke,passes=len(rows),
        exact=True,upstream=True,endpoint=True,controlled_cleanup=audit.get('controlled_cleanup'),
        atol=0,rtol=0,summary_atol=1e-12,summary_rtol=1e-10))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode',choices=['smoke','panel'])
    parser.add_argument('out',type=Path)
    parser.add_argument('--investigator-approved-panel',action='store_true')
    args = parser.parse_args()
    smoke = args.mode=='smoke'
    check(smoke != args.investigator_approved_panel,'explicit panel release required')
    args.out.mkdir(parents=True,exist_ok=smoke)
    check(not any((args.out/p).exists() for p in ('technical_validation.json','execution_audit.json',
          'provenance.json','endpoint_equivalence.csv')), 'nonempty run')
    try:
        execute(args.out,smoke)
    except Exception:
        write(args.out/'technical_validation.json',dict(passed=False,error=traceback.format_exc()))
        raise
