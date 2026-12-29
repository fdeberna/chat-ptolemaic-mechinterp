"""CPU-only tests. No new answer records or completion locks."""
import ast
import copy
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))

import stage7a4_release as r
import run_stage7a4 as cli

class Release(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p,cls.t,cls.i=r.approved_plan(False)
        cls.auth=r.read(r.AUTH)
        cls.proof=r.read(r.PROOF)
        cls.status=r.amended.verify_lock()

    def test_valid_authorization(self):
        r.decision(self.auth,self.proof,self.status)
        self.assertEqual(r.sha(r.AUTH),r.AUTH_PIN)
        self.assertEqual(r.sha(r.PROOF),r.PROOF_PIN)

    def test_missing_approval(self):
        for k,v in [('approved',False),('output','elsewhere'),('protocol_lock','wrong'),
                    ('production_records',481),('technical_proof_sha256','stale')]:
            with self.assertRaises(ValueError):
                r.decision(dict(self.auth,**{k:v}),self.proof,self.status)

    def test_no_technical_substitute(self):
        for k,v in [('passed',False),('records',6),('lock_sha256','old'),('mode','production')]:
            with self.assertRaises(ValueError):
                r.decision(self.auth,dict(self.proof,**{k:v}),self.status)

    def test_stale_code_lock(self):
        with self.assertRaisesRegex(ValueError,'stale production release'):
            r.validate_lock({'content':{},'production_lock':'wrong'},{'code':'changed'})

    def test_frozen_schedule(self):
        run=r.execution_plan(self.p,'test')
        self.assertEqual(run['records'],self.p['records'])
        self.assertEqual(run['preset'],self.p['preset'])
        self.assertNotEqual(run['run_identifier'],self.p['run_identifier'])
        r.grid(run['records'])
        self.assertEqual(30,len({s['sample_seed'] for s in run['records']}))

    def test_bad_grid(self):
        rows=self.p['records']
        for edited in [rows[:-1],rows[:-1]+[rows[0]],rows[:-1]+[dict(rows[-1],sample_seed=-1)],
                       rows[:-1]+[dict(rows[-1],condition='other')]]:
            with self.assertRaises(ValueError):
                r.grid(edited)

    def test_runtime_drift(self):
        run=r.execution_plan(self.p,'test')
        rt=r.expected_runtime(run)
        r.check_runtime(run,dict(rt,load_seconds=1,load_memory={}))
        for k in ('gpu','cuda_build','versions','model_config','adapter_config','run_identifier'):
            with self.assertRaises(ValueError):
                r.check_runtime(run,dict(rt,**{k:'changed'}))

    def test_actual_technical_records_rejected(self):
        for sub in ['smoke','repeat']:
            with self.assertRaisesRegex(ValueError,'unexpected saved ID'):
                r.amended.prior.verify_saved(r.amended.OUT/sub,self.p,self.t,self.i)

    def test_incomplete_temp_not_counted(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            rid=self.p['records'][0]['record_id']
            (root/(rid+'.tmp')).write_text('{')
            self.assertEqual(cli.scan(root,{rid}),set())
            (root/'unknown.tmp').touch()
            with self.assertRaises(ValueError):
                cli.scan(root,{rid})

    def test_missing_records_no_lock(self):
        with tempfile.TemporaryDirectory() as folder,patch.object(cli,'OUT',Path(folder)):
            run=r.execution_plan(self.p,'test')
            self.assertEqual(cli.validate_rows(run,self.t,self.i),{})
            self.assertFalse(cli.finish(run,{}))
            self.assertEqual(len(r.read(Path(folder)/'integrity_checks.json')['missing']),480)
            self.assertFalse((Path(folder)/'completion.json').exists())
            self.assertFalse((Path(folder)/'generation_manifest.jsonl').exists())

    def test_manifest_conflict(self):
        with self.assertRaisesRegex(ValueError,'frozen manifest changed'):
            cli.freeze_manifest(r.AUTH,b'changed')

    def test_actual_technical_checksum_rejected_on_change(self):
        tech=r.read(r.amended.OUT/'plan.json')
        row=r.read(next((r.amended.OUT/'smoke/conditions').glob('*.json')))
        tok=self.t['base' if row['spec']['condition']=='base' else 'lora']
        r.old.validate_record(row,row['spec'],tech,tok)
        with self.assertRaisesRegex(ValueError,'integrity'):
            r.old.validate_record(dict(row,record_sha256='bad'),row['spec'],tech,tok)
        with self.assertRaisesRegex(ValueError,'identity'):
            r.old.validate_record(row,row['spec'],self.p,tok)

    def test_cache_guard(self):
        with self.assertRaises(ValueError):
            r.old.check_cache_step([],17,4,4)
        with self.assertRaises(ValueError):
            r.old.check_cache_step([dict(cache_length=0,tokens=4)],3,1,4)

    def test_preserved_runtime(self):
        src=r.ROOT/'scripts'
        tech=(src/'stage7a3_runtime.py').read_text()
        prod=(src/'stage7a4_runtime.py').read_text()
        ast.parse(prod)
        for first,last in [('        quant =','        initial ='),('        def restored():','        def encoded('),
                           ('        def generate(s):','            r.update(spec=')]:
            self.assertEqual(tech[tech.index(first):tech.index(last)],prod[prod.index(first):prod.index(last)])
        self.assertEqual(prod.count('model.generate('),1)
        self.assertNotIn('technical_fixture',prod)

    def test_cpu_imports(self):
        self.assertNotIn('stage7a4_runtime',sys.modules)
        self.assertNotIn('torch',sys.modules)

if __name__=='__main__':
    unittest.main()
