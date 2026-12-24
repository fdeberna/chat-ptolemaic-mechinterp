"""One prospective release, CPU preflight and isolated technical session. No production mode."""
import argparse
import csv
import io
import unittest
import sys
from stage7a3_release import (V, OUT, NAMES, release, verify_lock, authorize, read, old,
                            sha, require, prior, runtime_inputs, preflight, verify_no_production)

def cpu():
    release()
    status=verify_lock()
    suite=unittest.defaultTestLoader.loadTestsFromNames(['test_stage7_confirmation','test_stage7a3_release'])
    log=io.StringIO()
    results=unittest.TextTestRunner(stream=log,verbosity=2).run(suite)
    print(log.getvalue())
    (V/'cpu_tests.txt').write_text(log.getvalue())
    passed=results.wasSuccessful() and not results.skipped and results.testsRun==21 and 'torch' not in sys.modules
    old.immutable(V/'cpu_results.json',dict(tests=results.testsRun,passed=passed,
                  lock_sha256=status['lock_sha256'],output_sha256=sha(V/'cpu_tests.txt')))
    require(passed,'CPU tests failed')
    preflight()
    print('CPU preflight passed',flush=True)

def gpu():
    from stage7a3_runtime import execute
    p,toks,inv=runtime_inputs()
    OUT.mkdir(mode=0o700,exist_ok=False)
    old.immutable(OUT/'plan.json',p)
    execute(OUT,p,toks,inv)
    # Exact production resume reader, bound to the real production plan, must reject these IDs.
    prod=prior.check_plan()
    for path in [OUT/'smoke',OUT/'repeat']:
        try:
            prior.verify_saved(path,prod,toks,inv)
        except ValueError as exc:
            require(str(exc)=='unexpected saved ID','wrong isolation failure')
        else:
            raise ValueError('technical resume accepted')
    old.immutable(V/'isolation.json',dict(passed=True,production_records=verify_no_production(),
        technical_resume_rejected=True,production_authorized=False))
    finish()

def finish():
    status=verify_lock()
    authorize('technical',status)
    require(verify_no_production()==0,'production records')
    files=['preflight_checks.json','runtime_validation.json','endpoint_equivalence.json',
           'restoration_checks.json','isolation.json','technical_only/completion.json']
    for f in files:
        require(read(V/f)['passed'] is True,f)
    with (V/'mask_validation.csv').open() as fp:
        rows=list(csv.DictReader(fp))
    require(len(rows)==16 and {r['condition'] for r in rows}==set(read(prior.D/'masks.json'))
            and all(r['passed']=='True' and int(r['base_projections_called'])==196 for r in rows),'masks')
    cache=read(V/'cache_and_replay_checks.json')
    records=cache['executions']
    require(cache['replay_identical'] and cache['all_fresh'] and
            [r['condition'] for r in records]==[*NAMES,'candidate_only'],'six conditions and replay')
    require(records[2]['token_sha256']==records[-1]['token_sha256'],'replay')
    for x in records:
        r=read(x['path'])
        require(r['record_sha256']==x['record_sha256']==old.digest(
            {k:v for k,v in r.items() if k!='record_sha256'}) and
            r['prompt_id']=='technical_fixture' and r['origin']=='smoke','record')
    outputs=files+['mask_validation.csv','cache_and_replay_checks.json','provenance.json',
                   'updated_protocol_status.json','cpu_tests.txt']
    outputs.extend(str(f.relative_to(V)) for f in OUT.rglob('*.json'))
    old.immutable(V/'technical_pass.json',dict(mode='technical',passed=True,records=7,
        distinct_conditions=6,lock_sha256=status['lock_sha256'],production_authorized=False,
        sha256={f:sha(V/f) for f in outputs}))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=('cpu','technical'))
    args=parser.parse_args()
    if args.stage=='cpu':
        try:
            cpu()
        except Exception as exc:
            if not (V/'preflight_checks.json').exists():
                old.atomic(V/'preflight_checks.json',dict(passed=False,reason=str(exc)))
            raise
    else:
        technical=read(V/'preflight_checks.json')
        require(technical['passed'],'preflight required')
        gpu()
