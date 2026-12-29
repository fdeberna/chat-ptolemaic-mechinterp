"""Stage 7A.4 immutable authorization and CPU checks. No execution entry point."""
import copy
import csv
import importlib.metadata
import itertools
import sys
from collections import Counter
from pathlib import Path

import stage7a3_release as amended
from stage7_design import (A, D, ROOT, PANEL, PRESET, TOPICS, FACT, CONTROLS, paths,
                           panel, inventory, seed, old, require, sha, read, digest)
from stage7_packets import allocation, validate_allocation

OUT = A/'stage7a4_confirmation_generation_20261221_095849'
AUTH = OUT/'production_authorization.json'
V = amended.V
PROOF = V/'technical_pass.json'
BASE = 'c77ab921477fc85c74475117c281434aea896f99eca319d019528dadd5c3064e'
AUTH_PIN = 'd42ee8fb725beb271d0056fe9c1ca74b8f1058ce07534180f27928d3673085be'
PROOF_PIN = '337d60525f775c98c36d9f0ad2f3a4f19c742714b8ce469d340e99e23e070a28'
DELIVERY = 'e413b43c05433490230cbaec7441d3f0a55ae45e8720097d2b26bcba875aab69'
ENV = Path('/home/fdebe/miniconda3/envs/copernicus2')
CODE = [ROOT/'scripts'/name for name in ('stage7a4_release.py','stage7a4_runtime.py',
        'run_stage7a4.py','stage7a4.sh','preflight_stage7a4.py')] + [ROOT/'tests/test_stage7a4.py']

def decision(auth, proof, status):
    require(auth['approved'] is True and auth['version']=='7A.4-v1' and
            auth['production_records']==480 and auth['output']==str(OUT) and
            auth['annotation_authorized'] is False,'authorization scope')
    require(proof['passed'] is True and proof['mode']=='technical' and
            proof['records']==7 and proof['distinct_conditions']==6 and
            proof['production_authorized'] is False,'technical proof')
    require(status['state']=='released' and status['version']=='7A.3-v1' and
            status['production_authorized'] is False and
            status['review_basis']==read(amended.APPROVAL)['review_basis'] and
            status['accepted_warnings']==read(amended.APPROVAL)['warnings'] and
            status['independent_reviews_documented']==0,'amended release')
    require(auth['protocol_lock']==proof['lock_sha256']==status['lock_sha256']==BASE,
            'protocol lock mismatch')
    require(auth['technical_proof_sha256']==PROOF_PIN,'wrong proof')

def check_sources(full):
    require(not OUT.is_symlink() and OUT.resolve()==OUT,'wrong production destination')
    require(Path(sys.prefix)==ENV and ROOT==Path('/home/fdebe/projects/chat-ptolemaic-mechinterp'),
            'wrong environment or repository')
    require(sha(AUTH)==AUTH_PIN and sha(PROOF)==PROOF_PIN,'approval or proof changed')
    auth,proof=read(AUTH),read(PROOF)
    decision(auth,proof,amended.verify_lock())
    for k,path in [('panel',PANEL),('masks',D/'masks.json'),('generation_plan',D/'generation_plan.json'),
                   ('preset',PRESET),('runtime',amended.OUT/'runtime_lock.json')]:
        require(sha(path)==auth[k+'_sha256'],'changed '+k)
    require(sha(V/'delivery_hashes.json')==DELIVERY,'amended delivery hash')
    for hashes in (read(V/'delivery_hashes.json'),proof['sha256']):
        for path,h in hashes.items():
            require(sha(V/path)==h,'amended evidence changed: '+path)
    if full:
        pv=read(D/'provenance.json')
        for group in ('locked_files','stage7a1','auxiliary','pinned_sources'):
            for path,h in pv[group].items():
                require(sha(path)==h,'source mismatch '+path)
        base,_=paths(read(PRESET))
        pre=read(V/'preflight_checks.json')
        require(base.name==pre['model_revision'] and
                sha(base/'model.safetensors.index.json')==pre['index_sha256'],'model index')
        for name,h in pre['shard_sha256'].items():
            require(sha(base/name)==h,'model shard changed '+name)

def grid(rows):
    names=set(read(D/'masks.json'))
    pids=[r['prompt_id'] for r in panel()]
    require(len(names)==16 and len(pids)==len(set(pids))==15,'axes')
    require(len(rows)==480 and len({r['record_id'] for r in rows})==480,'record coverage')
    expected={(pid,i,seed(pid,i),c) for pid,i,c in itertools.product(pids,[0,1],names)}
    require({(s['prompt_id'],s['sample_id'],s['sample_seed'],s['condition']) for s in rows}
            ==expected,'key × condition mismatch')

def approved_plan(full):
    check_sources(full)
    p=amended.prior.check_plan()
    grid(p['records'])
    require(Counter(r['topic'] for r in panel())==dict.fromkeys(TOPICS,3),'strata')
    require(set(FACT)==set(itertools.product([0,1],repeat=3)) and
            CONTROLS==[2,8,16,24],'factorial/control design')
    amended.disjoint(p,read(amended.OUT/'plan.json'))
    schedule=read(D/'private/allocation.json')
    validate_allocation(p,schedule)
    require(allocation(p)==schedule,'private allocation')
    env=read(amended.OUT/'plan.json')['execution_environment']
    require(sys.version==env['python'] and all(importlib.metadata.version(k)==v
            for k,v in env['packages'].items()),'runtime environment')
    gc=p['preset']['generation_config']
    require(gc==read(V/'runtime_validation.json')['generation_config']==read(PRESET)['generation_config'],
            'generation config drift')
    from transformers import AutoTokenizer, GenerationConfig
    require(GenerationConfig.from_dict(copy.deepcopy(gc)).to_dict()==gc,'effective config')
    toks={}
    for name,path in zip(('base','lora'),paths(p['preset'])):
        tok=AutoTokenizer.from_pretrained(path,local_files_only=True,use_fast=True)
        if tok.pad_token is None:
            tok.pad_token=tok.eos_token
        require(tok.eos_token_id==tok.pad_token_id==151643,'special tokens')
        for s in p['records']:
            require(tok(s['prompt_text'])['input_ids']==s['input_ids'],'tokenization changed')
        toks[name]=tok
    return p,toks,inventory()

def lock_data():
    files=CODE+[AUTH,PROOF,V/'delivery_hashes.json',D/'generation_plan.json',
                OUT/'preflight_checks.json',OUT/'cpu_tests.txt']
    return dict(version='7A.4-v1',parent=BASE,authorization=AUTH_PIN,proof=PROOF_PIN,
                files={str(f):sha(f) for f in files},
                execution_environment=read(amended.OUT/'plan.json')['execution_environment'])

def execution_plan(p,lock):
    obj=dict(p)
    obj.update(plan_id=obj.pop('run_identifier'),protocol_lock=BASE,production_lock=lock,
               approval_sha256=AUTH_PIN,technical_proof_sha256=PROOF_PIN,
               execution_environment=read(amended.OUT/'plan.json')['execution_environment'])
    obj['run_identifier']=digest(obj)
    return obj

def validate_lock(prov,current):
    require(prov['content']==current and prov['production_lock']==digest(current),
            'stale production release')
    pre=read(OUT/'preflight_checks.json')
    require(pre['passed'] is True and pre['cpu_tests_passed'] is True and
            pre['authorization']==AUTH_PIN and pre['protocol_lock']==BASE and
            pre['technical_proof']==PROOF_PIN,'missing preflight')

def released(full=True):
    prov=read(OUT/'provenance.json')
    validate_lock(prov,lock_data())
    p,toks,inv=approved_plan(full)
    run=execution_plan(p,prov['production_lock'])
    require(read(OUT/'generation_plan.json')==run and
            sha(OUT/'generation_plan.json')==prov['execution_plan_sha256'],'stale execution plan')
    return run,toks,inv

def expected_runtime(p):
    return dict(read(amended.OUT/'runtime_lock.json'),run_identifier=p['run_identifier'])

def check_runtime(p,runtime):
    require(amended.prior.runtime_contract(runtime)==expected_runtime(p),'GPU runtime contract drift')
    require(runtime['run_identifier']==p['run_identifier'] and
            p['mode']=='production','runtime identity')
