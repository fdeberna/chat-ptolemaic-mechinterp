"""Stage 7 CPU planning. No torch/model imports."""
import csv
import hashlib
import importlib.metadata
import itertools
import json
from pathlib import Path
from tokenizers import Tokenizer
import run_layer_localization as old
from run_layer_localization import ROOT, INVENTORY, PRESET, read, require, sha, digest

A = ROOT/'results/adapter_ablation'
D = A/'stage7a2_confirmation_preparation_20261221_080315'
PRIOR = A/'stage7a1_confirmation_design_20261221_074536'
PANEL = D/'final_prompt_panel.jsonl'
LOGICAL = 'proposed_prompt_panel.jsonl'
TOPICS = ['retrograde','daily','annual','Mercury/Venus','brightness']
FACT = {(0,0,0):'base',(0,1,0):'candidate_only',(1,0,0):'E4',(1,1,0):'E7',
        (0,0,1):'L7',(0,1,1):'L4',(1,0,1):'candidate_removed',(1,1,1):'intact'}
CONTROLS = [2,8,16,24]
U = set(range(1,29))
PIN = 'df5f659bb1cc494a5f3aad237b9a4a3e218898c8da8708c01ec428a16d17d647'
SCHEMA = A/'layer_localization_stage2/postrun_annotation_v2_1/reviewer_support/review_schema_v2.json'
RUBRIC = ROOT/'configs/annotation/contextual_v2_1'

def table(path, rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def inventory():
    with INVENTORY.open() as f:
        rows=list(csv.DictReader(f))
    names=set()
    for r in rows:
        i=int(r['saved_layer'])
        proj=r['projection']
        group='self_attn' if proj in ('q_proj','k_proj','v_proj','o_proj') else 'mlp'
        path=f'model.layers.{i-1}.{group}.{proj}'
        require(int(r['block_index'])==i-1 and r['base_module_path']==path and
                r['expected_peft_module_path']=='base_model.model.'+path,'module mapping')
        names.add((i,proj))
    require(len(rows)==196 and names==set(itertools.product(U,
        'q_proj k_proj v_proj o_proj up_proj gate_proj down_proj'.split())),'inventory coverage')
    return rows

def masks():
    active={name:{i for i in U if bits[0 if i<=4 else 1 if i<=7 else 2]}
            for bits,name in FACT.items()}
    for k in CONTROLS:
        t=set(range(k,k+3))
        active[f'only_{k}_{k+2}']=t
        active[f'without_{k}_{k+2}']=U-t
    return {n:dict(active_layers=sorted(t),disabled_layers=sorted(U-t),
                   active_module_count=7*len(t),disabled_module_count=7*(28-len(t)))
            for n,t in active.items()}

def validate_masks(data):
    expected=read(PRIOR/'proposed_masks.json')
    expected['candidate_only']=expected.pop('only_5_7')
    expected['candidate_removed']=expected.pop('without_5_7')
    disabled={n:sorted(U-set(t)) for n,t in expected.items()}
    for k in [4,7]:
        expected[f'E{k}']=disabled[f'L{k}']=list(range(1,k+1))
        expected[f'L{k}']=disabled[f'E{k}']=list(range(k+1,29))
    require(set(data)==set(expected) and len({tuple(m['active_layers']) for m in data.values()})==16,'conditions')
    for n,m in data.items():
        require(m['active_layers']==expected[n] and m['disabled_layers']==disabled[n] and
                all(type(i) is int for i in m['active_layers']+m['disabled_layers']) and
                m['active_module_count']==7*len(expected[n]) and
                m['disabled_module_count']==7*len(disabled[n]),'mask '+n)

def panel():
    return [json.loads(l) for l in PANEL.read_text().splitlines()]

def validate_panel(rows):
    require([(p['prompt_id'],p['topic']) for p in rows]==[
        (f's7_{a:02}_{b:02}',t) for a,t in enumerate(TOPICS,1) for b in range(1,4)],'panel identities')
    texts=[p['prompt_text'] for p in rows]
    require(len(set(texts))==15 and all(isinstance(t,str) and t.strip()==t and
        15<=len(t.split())<=35
        for t in texts),'panel texts')
    with (D/'prompt_revision_log.csv').open() as f:
        locked={r['prompt_id']:r['new_sha256'] for r in csv.DictReader(f)}
    require(all(hashlib.sha256(r['prompt_text'].encode()).hexdigest()==locked[r['prompt_id']] for r in rows),'wording changed')

def seed(pid,n):
    return int.from_bytes(hashlib.sha256(f'1234|{LOGICAL}|{pid}|{n}'.encode()).digest()[:8],'big')%2**31

def paths(preset):
    return (Path.home()/'.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots'/preset['revision'],
            Path(preset['adapter']))

def inputs():
    p=read(PRESET)
    base,adapter=paths(p)
    require(p['revision']=='d149729398750b98c0af14eb82c78cfe92750796' and p['seed_policy']['base_seed']==1234,'revision/seed')
    require(sha(old.CONTROLLER)==sha(A/'step2_validation/lora_ablation.py'),'controller changed')
    require(all(importlib.metadata.version(k)==v for k,v in p['versions'].items()),'package versions')
    for path in [adapter/'adapter_model.safetensors',adapter/'adapter_config.json',adapter/'tokenizer.json',base/'generation_config.json']:
        require(sha(path)==p['source_hashes'][str(path)],'source changed '+str(path))
    require(p['source_hashes'][str(adapter/'adapter_model.safetensors')]==PIN,'adapter digest')
    return p

def plan(smoke=False):
    p=inputs()
    inventory()
    data=read(D/'masks.json')
    validate_masks(data)
    rows=panel()
    validate_panel(rows)
    if smoke:
        fixture='The librarian placed a notebook on the desk and opened it because'
        require(fixture not in [r['prompt_text'] for r in rows],'fixture overlap')
        rows=[dict(prompt_id='technical_fixture',topic='fixture',prompt_text=fixture)]
    toks=[Tokenizer.from_file(str(d/'tokenizer.json')) for d in paths(p)]
    records=[]
    for r in rows:
        ids=[tok.encode(r['prompt_text']).ids for tok in toks]
        require(ids[0]==ids[1] and ids[0],'tokenizer mismatch')
        for n in range(1 if smoke else 2):
            for name,m in data.items():
                s=dict(**r,condition=name,input_ids=ids[0],sample_id=n,
                       sample_seed=seed(r['prompt_id'],n),**m)
                records.append(dict(**s,record_id=digest(s)[:24]))
    count=len(rows)*(1 if smoke else 2)*len(data)
    require(len(records)==len(set(r['record_id'] for r in records))==count and
            len({r['sample_seed'] for r in records})==count//16,'key coverage')
    p['seed_policy']['samples_per_prompt']=1 if smoke else 2
    obj=dict(sample_ids=[0] if smoke else [0,1],matched_keys=count//len(data),
             condition_count=len(data),preset_source_sha256=sha(PRESET),panel_version='7A.2-v1',logical_filename=LOGICAL,preset=p,
             panel_sha256=sha(PANEL),masks_sha256=sha(D/'masks.json'),
             mode='technical' if smoke else 'production',expected_records=count,records=records)
    return dict(obj,run_identifier=digest(obj))
