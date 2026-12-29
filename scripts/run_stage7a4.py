"""Fixed-directory WSL production CLI. Monitoring/validation never imports the GPU backend."""
import argparse
from collections import Counter
import datetime
import fcntl
import json
import math
import os
from pathlib import Path
import signal
import sys
import time
import traceback

from stage7a4_release import (OUT, V, amended, check_runtime, expected_runtime, grid,
                              old, read, released, require, sha)

def log(message):
    line=f"{datetime.datetime.now().astimezone().isoformat(timespec='seconds')} | {message}"
    with (OUT/'execution.log').open('a') as stream:
        print(line,file=stream,flush=True)
    print(line,flush=True)

def scan(folder,planned):
    require(not folder.is_symlink(),'record directory symlink')
    found=set()
    if folder.exists():
        for path in folder.iterdir():
            require(path.suffix in ('.tmp','.json') and path.stem in planned and
                    path.name==path.stem+path.suffix,'unexpected record filename')
            if path.suffix=='.tmp' and not path.exists() and not path.is_symlink():
                continue  # Concurrent monitor observed an atomic rename.
            require(not path.is_symlink() and path.is_file(),'irregular record file')
            if path.suffix=='.json':
                require(path.stem not in found,'duplicate record')
                found.add(path.stem)
    return found

def validate_rows(plan,toks,inv,monitor=False):
    planned={s['record_id'] for s in plan['records']}
    found=scan(OUT/'conditions',planned)
    runtime_file=OUT/'runtime_lock.json'
    if found or runtime_file.exists():
        require(not runtime_file.is_symlink() and read(runtime_file)==expected_runtime(plan),
                'missing or changed runtime lock')
    rows=amended.prior.verify_saved(OUT,plan,toks,inv)
    if not monitor:
        require(found==set(rows),'record set changed during validation')
    expected_factor=read(V/'restoration_checks.json')['final_factor_sha256']
    for rid,row in rows.items():
        require(row['production_lock']==plan['production_lock'] and
                row['authorization_sha256']==plan['approval_sha256'] and
                row['technical_proof_sha256']==plan['technical_proof_sha256'] and
                row['factor_sha256']==expected_factor,'foreign provenance')
        require(row['spec']['record_id']==rid and row['origin']=='full' and
                not row.get('historical_source') and math.isfinite(row['runtime_seconds']),
                'invalid production source')
        require(not Path(row['runtime_source']).is_symlink(),'runtime symlink')
        require(row['resources']['peak_allocated_bytes']>0 and
                row['resources']['peak_reserved_bytes']>=row['resources']['peak_allocated_bytes'],
                'invalid runtime resources')
        check_runtime(plan,read(row['runtime_source']))
    if (OUT/'completion.json').exists():
        require(len(rows)==480,'sealed run has missing records')
        completed=read(OUT/'completion.json')
        require(completed['passed'] is True and completed['run_identifier']==plan['run_identifier']
                and completed['production_lock']==plan['production_lock'] and completed['records']==480,
                'stale completion record')
        for name,h in completed['sha256'].items():
            require(Path(name).name==name and sha(OUT/name)==h,'sealed file changed')
    return rows

def reconcile(plan,rows):
    grid([r['spec'] for r in rows.values()])
    expected={s['record_id']:s for s in plan['records']}
    require({k:v['spec'] for k,v in rows.items()}==expected,'manifest linkage')

def freeze_manifest(path,content):
    if path.exists():
        require(path.read_bytes()==content,'frozen manifest changed')
    else:
        temp=path.with_suffix('.tmp')
        temp.write_bytes(content)
        temp.replace(path)

def finish(plan,rows):
    missing=[s['record_id'] for s in plan['records'] if s['record_id'] not in rows]
    identity=dict(run_identifier=plan['run_identifier'],production_lock=plan['production_lock'],
                  records=len(rows),expected=480)
    if missing:
        require(not any((OUT/f).exists() for f in ('completion.json','generation_manifest.jsonl',
                'operational_summary.json')),'missing records after finalization')
        old.atomic(OUT/'integrity_checks.json',dict(identity,complete=False,missing=missing))
        return False
    require(not (OUT/'runtime_violation.json').exists(),'unresolved runtime violation')
    reconcile(plan,rows)
    lines=[]
    for spec in plan['records']:
        rid=spec['record_id']
        row=rows[rid]
        path=OUT/'conditions'/(rid+'.json')
        require(read(path)==row,'record changed before sealing')
        item=dict(record_id=rid,condition=spec['condition'],prompt_id=spec['prompt_id'],
                  sample_id=spec['sample_id'],sample_seed=spec['sample_seed'],
                  record_sha256=row['record_sha256'],file_sha256=sha(path),
                  file=str(path.relative_to(OUT)),runtime_sha256=row['runtime_sha256'],
                  run_identifier=plan['run_identifier'])
        lines.append(json.dumps(item,sort_keys=True)+'\n')
    manifest=OUT/'generation_manifest.jsonl'
    freeze_manifest(manifest,''.join(lines).encode())
    summary=dict(identity,stopping_reasons=dict(Counter(r['stopping_reason'] for r in rows.values())),
                 generated_tokens=sum(r['generated_tokens'] for r in rows.values()),
                 generation_seconds=math.fsum(r['runtime_seconds'] for r in rows.values()),
                 sessions=len({r['runtime_source'] for r in rows.values()}),
                 peak_record_gpu_bytes=max(r['resources']['peak_allocated_bytes'] for r in rows.values()))
    old.immutable(OUT/'operational_summary.json',summary)
    checks=dict(identity,complete=True,missing=[],keys_per_condition=30,conditions_per_key=16,
                samples_per_prompt_condition=2,cache_trace_and_restoration=True,
                checksums=True,linkage=True,manifest_sha256=sha(manifest))
    checkfile=OUT/'integrity_checks.json'
    if (OUT/'completion.json').exists() or (checkfile.exists() and read(checkfile).get('complete')):
        old.immutable(checkfile,checks)
    else:
        old.atomic(checkfile,checks)
    files=['generation_manifest.jsonl','operational_summary.json','integrity_checks.json',
           'runtime_lock.json','generation_plan.json','production_authorization.json','provenance.json']
    old.immutable(OUT/'completion.json',dict(identity,passed=True,
                  sha256={name:sha(OUT/name) for name in files}))
    return True

def status(plan,toks,inv):
    rows=validate_rows(plan,toks,inv,True)
    n=len(rows)
    print(f'{n}/480 verified | {480-n} remaining | {100*n/480:.1f}% | '
          f'completion file present: {(OUT/"completion.json").exists()}')
    if n<480:
        print('Next missing record:',next(s['record_id'] for s in plan['records'] if s['record_id'] not in rows))

def main(mode):
    if mode=='status':
        status(*released(full=False))
        return 0
    with (OUT/'.writer.lock').open('a') as handle:
        fcntl.flock(handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
        stop=False
        def interrupt(signum,frame):
            nonlocal stop
            if stop:
                raise KeyboardInterrupt
            stop=True
            os.write(2,b'Stop requested. Waiting for a safe record boundary.\n')
        if mode in ('run','resume'):
            signal.signal(signal.SIGINT,interrupt)
            signal.signal(signal.SIGTERM,interrupt)
        log(f'{mode}: validating release, snapshot and records (pid {os.getpid()})')
        plan,toks,inv=released()
        require(not (OUT/'runtime_violation.json').exists(),'unresolved runtime violation')
        saved=validate_rows(plan,toks,inv)
        log(f'{len(saved)}/480 verified, {480-len(saved)} remaining')
        if len(saved)<480 and mode!='validate' and not stop:
            require(not (OUT/'generation_manifest.jsonl').exists() and
                    not (OUT/'operational_summary.json').exists(),'partial record loss')
            from stage7a4_runtime import execute
            execute(plan,saved,lambda:stop,log)
            # Recheck the release and all files independently of the in-memory skip set.
            plan,toks,inv=released(full=False)
            saved=validate_rows(plan,toks,inv)
        if finish(plan,saved):
            log('480/480 complete. Manifest and completion lock verified.')
            return 0
        log(f'Incomplete: {len(saved)}/480 verified. Missing IDs in integrity_checks.json. No completion lock.')
        return 130 if stop else 2

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=('run','resume','status','validate'))
    args=parser.parse_args()
    try:
        sys.exit(main(args.mode))
    except (Exception,KeyboardInterrupt) as exc:
        # Never echo record contents, token strings, or serialized exception arguments.
        trace=traceback.extract_tb(exc.__traceback__)
        reason=type(exc).__name__
        if isinstance(exc,ValueError) and trace[-1].name=='require':
            reason+=' '+str(exc)
        locations=[f'{Path(f.filename).name}:{f.lineno}' for f in trace]
        log(f'STOP {reason} | '+', '.join(locations))
        sys.exit(130 if isinstance(exc,KeyboardInterrupt) else 1)
