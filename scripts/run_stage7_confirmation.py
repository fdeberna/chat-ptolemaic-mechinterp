"""Stage 7 runner. CPU validation by default. No automatic GPU fallback."""
import argparse
import copy
import importlib.metadata
import sys
from pathlib import Path
from stage7_design import (D, ROOT, SCHEMA, RUBRIC, PRIOR, PANEL, INVENTORY,
                           PRESET, plan, paths, inventory, old, require, sha, read, digest)

def locked_files():
    src=ROOT/'scripts'
    files=[PANEL,PRESET,INVENTORY,old.CONTROLLER,Path(old.__file__),Path(__file__),SCHEMA,
           PRIOR/'proposed_masks.json',RUBRIC/'review_protocol_v2_1.md',RUBRIC/'ANNOTATION_SESSION_PROMPT.md',
           ROOT/'tests/test_stage7_confirmation.py']
    files += [src/(s+'.py') for s in ['stage7_design','stage7_runtime','stage7_packets',
        'stage7_analysis','stage7_norms','validate_contextual_batch','verify_contextual_packet',
        'prepare_reconciled_blinded_reassessment']]
    files += [D/name for name in ['final_protocol.md','analysis_plan.md','prompt_revision_log.csv',
        'masks.json','conditions.csv','generation_plan.json','private/allocation.json']]
    for folder in paths(read(PRESET)):
        files.extend(folder/name for name in ['config.json','generation_config.json','adapter_config.json',
           'tokenizer.json','tokenizer_config.json','special_tokens_map.json','vocab.json','merges.txt']
           if (folder/name).is_file())
    return {str(p):sha(p) for p in files}

def verify_lock():
    hashes=locked_files()
    status=read(D/'protocol_status.json')
    require(status['lock_sha256']==digest(hashes) and
            read(D/'provenance.json')['locked_files']==hashes,'stale protocol hashes')
    return status

def authorize(mode,status):
    require(mode in ('production','technical'),'mode')
    require(status.get(mode+'_authorized') is True,'not authorized: '+mode)
    if mode=='production':
        require(status.get('state')=='frozen' and status.get('independent_review')=='resolved'
                and status.get('protocol_approved') is True,'review or protocol pending')
    path=D/(mode+'_approval.json')
    require(sha(path)==status[mode+'_approval_sha256'],'approval changed')
    approval=read(path)
    require(approval['mode']==mode and approval['lock_sha256']==status['lock_sha256']
            and approval['approved_by'].strip() and approval['approved'] is True,'approval mismatch')
    if mode=='production':
        evidence=approval['evidence']
        for key in ('review1','review2','resolution','technical_pass'):
            require(sha(evidence[key]['path'])==evidence[key]['sha256'],'evidence changed')
        require(evidence['review1']['sha256']!=evidence['review2']['sha256'],'duplicate reviews')
        ids={p['prompt_id'] for p in old.read(D/'generation_plan.json')['records']}
        for key in ('review1','review2','resolution'):
            doc=read(evidence[key]['path'])
            require(doc['panel_sha256']==sha(PANEL) and set(doc['decisions'])==ids and
                all(d in ('accept','revise','reject') for d in doc['decisions'].values()),'incomplete review')
            if key=='resolution':
                require(set(doc['decisions'].values())=={'accept'},'unresolved text')
        reviewers={read(evidence[k]['path'])['reviewer_id'].strip() for k in ('review1','review2')}
        require(len(reviewers)==2 and '' not in reviewers,'reviewer identities')
        smoke=read(evidence['technical_pass']['path'])
        require(smoke['passed'] is True and smoke['lock_sha256']==status['lock_sha256']
                and smoke['mode']=='technical' and smoke['records']==4,'technical validation pending')
    return sha(path)

def check_plan():
    result=plan()
    require(read(D/'generation_plan.json')==result,'plan drift')
    return result

def preflight(mode):
    status=verify_lock()
    approval=authorize(mode,status)
    production=check_plan()
    obj=production if mode=='production' else plan(True)
    from transformers import AutoTokenizer, GenerationConfig
    preset=obj['preset']
    require(GenerationConfig.from_dict(copy.deepcopy(preset['generation_config'])).to_dict()
            ==preset['generation_config'],'effective config mismatch')
    toks={}
    for label,folder in zip(('base','lora'),paths(preset)):
        tok=AutoTokenizer.from_pretrained(folder,local_files_only=True,use_fast=True)
        if tok.pad_token is None:
            tok.pad_token=tok.eos_token
        require(tok.eos_token_id==tok.pad_token_id==151643,'special tokens')
        for s in obj['records']:
            require(tok(s['prompt_text'])['input_ids']==s['input_ids'],'tokenization drift')
        toks[label]=tok
    obj['lock_sha256']=status['lock_sha256']
    obj['approval_sha256']=approval
    obj['execution_environment']=dict(python=sys.version,packages={p:importlib.metadata.version(p)
        for p in [*preset['versions'],'tokenizers','accelerate','numpy','safetensors']})
    obj['plan_id']=obj.pop('run_identifier')
    obj['run_identifier']=digest(obj)
    return obj,toks,inventory()

def runtime_contract(runtime):
    return {k:v for k,v in runtime.items() if k not in ('load_seconds','load_memory')}

def verify_saved(out,p,toks,inv):
    specs={r['record_id']:r for r in p['records']}
    stored={}
    for path in (out/'conditions').glob('*.json'):
        require(path.stem in specs,'unexpected saved ID')
        s=specs[path.stem]
        r=read(path)
        old.validate_record(r,s,p,toks['base' if s['condition']=='base' else 'lora'])
        require(r['adapter_restored'] is True and r['hooks_removed'] is True and r['origin']=='full','state')
        require(r['disabled_modules']==[m['expected_peft_module_path'] for m in inv
            if int(m['saved_layer']) in s['disabled_layers']],'disabled modules')
        trace=[]
        for item in r['cache_trace']:
            old.check_cache_step(trace,item['cache_length'],item['tokens'],len(s['input_ids']))
            trace.append(item)
        require(len(trace)==r['generated_tokens'],'cache coverage')
        runtime=Path(r['runtime_source'])
        require(runtime.parent==out and runtime.name.startswith('runtime_') and
                sha(runtime)==r['runtime_sha256'] and
                runtime_contract(read(runtime))==read(out/'runtime_lock.json') and
                read(runtime)['run_identifier']==p['run_identifier'],'runtime mismatch')
        stored[path.stem]=r
    return stored

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--mode',choices=['validate','technical','production'],default='validate')
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.mode=='validate':
        verify_lock()
        print('CPU plan verified:',check_plan()['expected_records'])
        return
    p,toks,inv=preflight(args.mode)
    require(args.out is not None,'dedicated run directory required')
    out=args.out.resolve()
    require(out.parent==D.parent and out.name.startswith('stage7_'+args.mode+'_'),'use dedicated sibling directory')
    out.mkdir(exist_ok=True)
    import fcntl
    with (out/'.session').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        old.immutable(out/'plan.json',p)
        saved=verify_saved(out,p,toks,inv)
        if (out/'completion.json').exists():
            require(args.mode=='production' and len(saved)==p['expected_records']
                and read(out/'completion.json')['run_identifier']==p['run_identifier']
                and read(out/'completion.json')['records']==len(saved)
                and read(out/'completion.json')['passed'] is True,'completion mismatch')
            return
        from stage7_runtime import execute
        execute(out,p,toks,inv,args.mode=='technical',saved)

if __name__=='__main__':
    main()
