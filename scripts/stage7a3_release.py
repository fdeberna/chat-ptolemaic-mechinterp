"""Versioned Stage 7A.3 release gate. Stage 7A.2 is an immutable input."""
import copy
import csv
import importlib.metadata
import itertools
import sys
from pathlib import Path
from collections import Counter
import run_stage7_confirmation as prior
from stage7_design import (A, ROOT, D, PANEL, FACT, CONTROLS, old, panel, plan,
                           read, require, sha, digest, paths, inventory)
from stage7_packets import allocation, validate_allocation

V = A/'stage7a3_technical_validation_20261221_082306'
OUT = V/'technical_only'
APPROVAL = V/'investigator_acceptance.json'
PIN = 'c918772fa363a981757e207e70a512606ec67ddf4dc3115a92c1faf15335580c'
PARENT = 'ccc241f3f91bc9742b26186c49a99afd57a2aeafd253349597766a371ec78146'
NAMES = ('base','intact','candidate_only','candidate_removed','E7','only_8_10')
WARN = {'s7_03_03','s7_02_01','s7_04_03'}

def validate_decision(doc):
    require(doc['approved'] is True and doc['scope']=='technical' and
            doc['independent_reviews_documented']==0 and doc['version']=='7A.3-v1',
            'decision scope')
    require(doc['amendment_sha256']==sha(V/'protocol_amendment.md') and
            doc['panel_sha256']==sha(PANEL) and
            doc['screening_sha256']==sha(D/'prompt_review_status.csv'),'decision binding')
    require(doc['accepted_ids']==[r['prompt_id'] for r in panel()] and
            set(doc['warnings'])==WARN and all(doc['warnings'].values()),'incomplete acceptance')

def files():
    files=prior.locked_files()
    for p in [D/'provenance.json',D/'protocol_status.json',D/'prompt_review_status.csv',
              APPROVAL,V/'protocol_amendment.md',V/'commands.sh',Path(__file__),
              ROOT/'scripts/stage7a3_runtime.py',ROOT/'scripts/run_stage7a3.py',
              ROOT/'tests/test_stage7a3_release.py']:
        files[str(p.resolve())]=sha(p)
    return files

def release():
    parent=prior.verify_lock()
    require(parent['lock_sha256']==PARENT and parent['independent_review']=='pending',
            'historical lock')
    require(sha(APPROVAL)==PIN,'acceptance altered')
    validate_decision(read(APPROVAL))
    locked=files()
    h=digest(locked)
    old.immutable(V/'provenance.json',dict(parent_lock=PARENT,lock_sha256=h,
        locked_files=locked,approval_sha256=PIN,protocol_version='7A.3-v1'))
    old.immutable(V/'updated_protocol_status.json',dict(state='released',version='7A.3-v1',
        technical_authorized=True,production_authorized=False,review_basis=read(APPROVAL)['review_basis'],
        independent_reviews_documented=0,old_requirement='superseded while pending',
        accepted_warnings=read(APPROVAL)['warnings'],lock_sha256=h,approval_sha256=PIN,
        production_requires=['verified Stage 7A.3 technical pass','explicit Stage 7A.4 authorization']))

def verify_lock():
    require(prior.verify_lock()['lock_sha256']==PARENT,'historical lock changed')
    status=read(V/'updated_protocol_status.json')
    pv=read(V/'provenance.json')
    locked=files()
    require(locked==pv['locked_files'] and pv['parent_lock']==PARENT and
            digest(locked)==status['lock_sha256']==pv['lock_sha256'],'stale release')
    require(status['approval_sha256']==sha(APPROVAL)==pv['approval_sha256']==PIN,'decision digest')
    validate_decision(read(APPROVAL))
    return status

def authorize(mode,status):
    require(status['state']=='released' and status['version']=='7A.3-v1'
            and status['review_basis']==read(APPROVAL)['review_basis']
            and status['accepted_warnings']==read(APPROVAL)['warnings']
            and status['independent_reviews_documented']==0,'amended review evidence')
    require(mode=='technical' and status['technical_authorized'] is True and
            status['production_authorized'] is False,'Stage 7A.4 not authorized')
    require(status==verify_lock(),'different release')
    return PIN

def verify_no_production():
    candidates=[p for p in A.glob('stage7*') if p.is_dir()]
    found=[str(p) for root in candidates for p in root.rglob('conditions/*.json')
           if OUT not in p.parents]
    require(not found and not list(A.glob('stage7_production_*')),'unexpected production records')
    return len(found)

def disjoint(prod,tech):
    require(tech['mode']=='technical' and prod['mode']=='production','mode mismatch')
    for field in ['prompt_id','prompt_text','record_id','sample_seed']:
        require(not {s[field] for s in tech['records']} & {s[field] for s in prod['records']},
                'technical overlap '+field)
    require(all(s['prompt_id']=='technical_fixture' and s['sample_id']==0 for s in tech['records'])
            and len(tech['records'])==16,'nonpanel only')

def preflight():
    status=verify_lock()
    authorize('technical',status)
    p=prior.check_plan()
    t=plan(True)
    disjoint(p,t)
    pv=read(D/'provenance.json')
    counts={}
    for group in ['locked_files','stage7a1','auxiliary','pinned_sources']:
        for path,h in pv[group].items():
            require(sha(path)==h,'hash mismatch '+path)
        counts[group]=len(pv[group])
    with (D/'prompt_revision_log.csv').open() as stream:
        log=list(csv.DictReader(stream))
    import hashlib
    require(len(log)==15 and all(r['new_sha256']==hashlib.sha256(s['prompt_text'].encode()).hexdigest()
        and r['prompt_id']==s['prompt_id'] and r['new_text']==s['prompt_text']
        for r,s in zip(log,panel())),'panel text hash')
    records=p['records']
    keys=Counter((r['prompt_id'],r['sample_id'],r['sample_seed']) for r in records)
    require(len(keys)==30 and set(keys.values())=={16} and len(records)==480,'keys')
    masks=read(D/'masks.json')
    require(set(FACT)==set(itertools.product([0,1],repeat=3)) and CONTROLS==[2,8,16,24],
            'factorial and controls')
    require({tuple(m['active_layers']) for m in masks.values()}==
            {tuple(m['disabled_layers']) for m in masks.values()},'complements')
    layout=read(D/'private/allocation.json')
    validate_allocation(p,layout)
    require(layout==allocation(p),'schedule mismatch')
    test=read(V/'cpu_results.json')
    require(test['passed'] is True and test['lock_sha256']==status['lock_sha256'] and
            test['output_sha256']==sha(V/'cpu_tests.txt'),'CPU tests required')
    snap,adapter=paths(p['preset'])
    index=snap/'model.safetensors.index.json'
    shards=sorted(set(read(index)['weight_map'].values()))
    require(len(shards)==4,'shards')
    shard_hashes={}
    for name in shards:
        path=snap/name
        shard_hashes[name]=sha(path)
        require(shard_hashes[name]==path.resolve().name,'model blob mismatch '+name)
    checks=dict(lock_sha256=status['lock_sha256'],hash_counts=counts,
        production_records_found=verify_no_production(),model_revision=snap.name,
        shard_sha256=shard_hashes,index_sha256=sha(index),adapter_sha256=sha(adapter/'adapter_model.safetensors'),
        panel_sha256=sha(PANEL),plan_sha256=sha(D/'generation_plan.json'),factorial_cells=8,
        control_starts=CONTROLS,conditions=len(masks),modules=len(inventory()),keys=len(keys),
        records=len(records),private_allocation_sha256=sha(D/'private/allocation.json'),
        primary_packets=len(layout['primary']),audit_packets=len(layout['repeat']),
        cpu_tests=test,fixture_disjoint=True,passed=True)
    old.immutable(V/'preflight_checks.json',checks)

def runtime_inputs():
    status=verify_lock()
    approval=authorize('technical',status)
    checks=read(V/'preflight_checks.json')
    require(checks['passed'] is True and checks['lock_sha256']==status['lock_sha256']
            and checks['cpu_tests']==read(V/'cpu_results.json') and
            sha(V/'cpu_tests.txt')==checks['cpu_tests']['output_sha256'],'unverified preflight')
    require(verify_no_production()==0 and not OUT.exists(),'one-shot isolated technical session')
    p=prior.check_plan()
    obj=plan(True)
    disjoint(p,obj)
    from transformers import AutoTokenizer, GenerationConfig
    toks={}
    for label,folder in zip(('base','lora'),paths(obj['preset'])):
        tok=AutoTokenizer.from_pretrained(folder,local_files_only=True,use_fast=True)
        if tok.pad_token is None:
            tok.pad_token=tok.eos_token
        require(tok.eos_token_id==tok.pad_token_id==151643,'special tokens')
        for s in obj['records']+p['records']:
            require(tok(s['prompt_text'])['input_ids']==s['input_ids'],'tokenization drift')
        toks[label]=tok
    gc=obj['preset']['generation_config']
    require(gc==p['preset']['generation_config']==GenerationConfig.from_dict(copy.deepcopy(gc)).to_dict(),
            'effective settings')
    obj.update(lock_sha256=status['lock_sha256'],approval_sha256=approval,plan_id=obj.pop('run_identifier'),
        execution_environment=dict(python=sys.version,packages={k:importlib.metadata.version(k)
        for k in [*p['preset']['versions'],'tokenizers','accelerate','numpy','safetensors']}))
    obj['run_identifier']=digest(obj)
    return obj,toks,inventory()
