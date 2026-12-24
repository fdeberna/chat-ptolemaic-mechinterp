"""One-time, CPU-only release preparation. Never calls the generation entry point."""
import io
import os
import sys
import unittest
from pathlib import Path
import stage7a4_release as r
from run_stage7a4 import validate_rows

def prepare():
    out=r.OUT
    r.require(os.environ.get('USE_TORCH')=='0' and os.environ.get('CUDA_VISIBLE_DEVICES')=='',
              'CPU-only invocation required')
    r.require(not any((out/f).exists() for f in ('provenance.json','generation_plan.json',
              'conditions','completion.json','runtime_lock.json','preflight_checks.json')),
              'already prepared or contaminated destination')
    log=io.StringIO()
    suite=unittest.defaultTestLoader.loadTestsFromName('test_stage7a4')
    tests=unittest.TextTestRunner(stream=log,verbosity=2).run(suite)
    print(log.getvalue(),flush=True)
    r.require(tests.wasSuccessful() and not tests.skipped and tests.testsRun==15,'CPU tests failed')
    p,toks,inv=r.approved_plan(full=True)
    r.require('torch' not in sys.modules and not validate_rows(p,toks,inv),'CPU-only empty destination')
    r.require(r.amended.verify_no_production()==0,'unexpected Stage 7 records')
    pre=r.read(r.V/'preflight_checks.json')
    r.require(pre['passed'] and pre['records']==480 and pre['keys']==30,'preflight reference')
    with (out/'cpu_tests.txt').open('x') as f:
        f.write(log.getvalue())
    checks=dict(passed=True,protocol_lock=r.BASE,authorization=r.AUTH_PIN,technical_proof=r.PROOF_PIN,
                cpu_tests_passed=True,tests=tests.testsRun,torch_loaded=False,production_records=0,
                repository=str(r.ROOT),interpreter=sys.executable,prompts=15,strata=5,
                conditions=16,matched_keys=30,samples_per_prompt=2,expected_records=480,
                factorial_cells=8,controls=['2-4','8-10','16-18','24-26'],modules=len(inv),
                allocation_reconstructed=True,primary_packets=40,repeat_packets=4,
                tokenizer_agreement=True,effective_generation_config_equal=True,
                technical_records_rejected=True,technical_digests=len(r.read(r.PROOF)['sha256']),
                approval_source=str(r.AUTH),frozen_plan=str(r.D/'generation_plan.json'),
                verified_inputs={k:pre[k] for k in ('adapter_sha256','model_revision','shard_sha256',
                    'panel_sha256','plan_sha256','private_allocation_sha256')})
    r.old.immutable(out/'preflight_checks.json',checks)
    data=r.lock_data()
    lock=r.digest(data)
    obj=r.execution_plan(p,lock)
    r.old.immutable(out/'generation_plan.json',obj)
    r.old.immutable(out/'provenance.json',dict(content=data,production_lock=lock,
                    execution_plan_sha256=r.sha(out/'generation_plan.json')))
    verified,_,_=r.released(full=False)
    r.require(verified==obj and verified['records']==p['records'],'release verification')
    print('CPU checks passed. Production lock',lock)

if __name__=='__main__':
    prepare()
