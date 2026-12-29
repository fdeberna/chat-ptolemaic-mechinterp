"""Offline tests only. Run with PYTHONPATH=src:scripts:tests."""
import copy
import itertools
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import run_stage7_confirmation as runner
import stage7_design as design
import stage7_packets as packets
from stage7_analysis import matched, summarize, transitions
from stage7_norms import squared
from stage7_design import D, read, old
from ptolemaic_mechinterp.interventions import lora_ablation as ctrl
from test_layer_localization import Parameter, Module

class Stage7(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=runner.check_plan()
        cls.m=read(D/'masks.json')

    def test_design(self):
        self.assertEqual(set(design.FACT),set(itertools.product([0,1],repeat=3)))
        self.assertEqual(len(set(design.FACT.values())),8)
        self.assertEqual(len(self.m),16)
        counts=Counter(m['active_module_count'] for m in self.m.values())
        self.assertEqual(counts,{0:1,196:1,21:5,175:5,28:1,49:1,147:1,168:1})
        self.assertEqual({tuple(m['active_layers']) for m in self.m.values()},
                         {tuple(m['disabled_layers']) for m in self.m.values()})
        for m in self.m.values():
            self.assertEqual(m['active_module_count']+m['disabled_module_count'],196)
            for key in ['active','disabled']:
                self.assertEqual(sum(int(r['saved_layer']) in m[key+'_layers']
                    for r in design.inventory()),m[key+'_module_count'])
        self.assertFalse(self.m['base']['active_layers'])
        self.assertFalse(self.m['intact']['disabled_layers'])

    def test_bad_masks(self):
        for field in ['disabled_layers','active_layers']:
            bad=copy.deepcopy(self.m)
            bad['candidate_only'][field].append(29)
            with self.assertRaises(ValueError):
                design.validate_masks(bad)

    def test_panel(self):
        rows=design.panel()
        for k in ['topic','prompt_id','prompt_text']:
            bad=copy.deepcopy(rows)
            bad[0][k]=rows[-1][k]
            with self.assertRaises(ValueError):
                design.validate_panel(bad)
        self.assertEqual(len(set(r['prompt_id'] for r in rows)),15)
        self.assertEqual(Counter(r['topic'] for r in rows),dict.fromkeys(design.TOPICS,3))
        import json
        prev=[json.loads(t) for t in (design.PRIOR/'proposed_prompt_panel.jsonl').read_text().splitlines()]
        self.assertEqual([x['prompt_id'] for x,y in zip(prev,rows) if x['prompt_text']!=y['prompt_text']],
                         ['s7_01_01','s7_03_03','s7_04_03','s7_05_03'])

    def test_seeds_and_keys(self):
        self.assertEqual(design.seed('s7_01_01',0),1322726761)
        self.assertEqual(design.seed('s7_05_03',1),1394011663)
        r=self.p['records']
        self.assertEqual(len({s['record_id'] for s in r}),480)
        self.assertEqual(len({s['sample_seed'] for s in r}),30)
        self.assertEqual({(s['prompt_id'],s['sample_id'],s['condition']) for s in r},
            set(itertools.product([x['prompt_id'] for x in design.panel()],[0,1],self.m)))
        self.assertTrue(all(design.seed(s['prompt_id'],s['sample_id'])==s['sample_seed'] for s in r))

    def test_nonpanel_metadata_only(self):
        p=design.plan(True)
        self.assertEqual(p['expected_records'],16)
        self.assertTrue(set(s['prompt_text'] for s in p['records']).isdisjoint(
            s['prompt_text'] for s in self.p['records']))

    def test_pending_and_stale_locks(self):
        for mode in ['technical','production']:
            with self.assertRaises(ValueError):
                runner.authorize(mode,{'state':'pending'})
        with self.assertRaises(ValueError):
            runner.authorize('production',dict(production_authorized=True,state='pending'))
        with patch.object(runner,'locked_files',return_value={'stale':'hash'}),patch.object(
             runner,'read',return_value={'lock_sha256':'wrong'}):
            with self.assertRaises(ValueError):
                runner.verify_lock()

    def test_atomic_resume(self):
        class Tok:
            def __len__(self):return 200000
            def decode(self,tokens,**kw):return ''
        s=next(r for r in self.p['records'] if r['condition']=='intact')
        with tempfile.TemporaryDirectory() as path:
            out=Path(path)
            rt=dict(run_identifier=self.p['run_identifier'],gpu='fixture')
            old.atomic(out/'runtime_x.json',rt)
            old.immutable(out/'runtime_lock.json',rt)
            r={k:s[k] for k in ('prompt_id','sample_seed','sample_id','prompt_text','input_ids','active_layers')}
            r.update(spec=s,run_identifier=self.p['run_identifier'],generation_config=self.p['preset']['generation_config'],
                     runtime_source=str(out/'runtime_x.json'),runtime_sha256=old.sha(out/'runtime_x.json'),
                     origin='full',adapter_restored=True,hooks_removed=True,disabled_modules=[],
                     cache_trace=[dict(cache_length=0,tokens=len(s['input_ids']))],disabled_saved_layers=[],
                     generated_token_ids=[151643],generated_tokens=1,continuation='',runtime_seconds=0,stopping_reason='eos')
            record=old.save_record(out,r,s,self.p,Tok())
            def resume():
                return runner.verify_saved(out,self.p,{'lora':Tok()},design.inventory())
            self.assertEqual(list(resume()),[s['record_id']])
            self.assertFalse(list(out.rglob('*.tmp')))
            with self.assertRaises(ValueError):
                old.validate_record(record,dict(s,sample_seed=1),self.p,Tok())
            with self.assertRaises(ValueError):
                old.validate_record(dict(record,continuation='changed'),s,self.p,Tok())
            with self.assertRaises(ValueError):
                old.immutable(out/'runtime_lock.json',dict(rt,gpu='changed'))
            old.atomic(out/'runtime_x.json',dict(rt,gpu='changed'))
            with self.assertRaises(ValueError):
                resume()

    def test_controller_all_masks(self):
        params={str(i):Parameter() for i in range(196)}
        modules={k:Module(v) for k,v in params.items()}
        model=SimpleNamespace(named_parameters=lambda:params.items())
        inv=[dict(saved_layer=i//7+1,expected_peft_module_path=str(i)) for i in range(196)]
        initial=ctrl.adapter_state(model,modules)
        with patch.object(ctrl,'validate_ablation_inventory',return_value=modules):
            for m in self.m.values():
                for fail in (False,True):
                    try:
                        with ctrl.ablate_lora_blocks(model,inv,m['disabled_layers']):
                            self.assertEqual([k for k,v in modules.items() if v.disable_adapters],
                                [str(i) for i in range(196) if i//7+1 in m['disabled_layers']])
                            if fail:raise ArithmeticError
                    except ArithmeticError:
                        self.assertTrue(fail)
                    self.assertEqual(ctrl.adapter_state(model,modules),initial)

    def test_saturated_and_matched(self):
        rng=np.random.default_rng(7)
        y={k:rng.integers(0,2,30) for k in self.m}
        r=matched(y)
        np.testing.assert_array_equal(r['d10'],y['E7']-y['E4'])
        np.testing.assert_array_equal(r['d01'],y['L4']-y['L7'])
        np.testing.assert_array_equal(r['DN_2'],y['without_2_4']-y['candidate_removed'])
        for bits,k in design.FACT.items():
            y[k]=np.full(30,int(all(bits)))
        r=matched(y)
        self.assertTrue((r['beta_ACB']==1).all() and (r['average_C']==.25).all())
        self.assertTrue((r['d11']==1).all() and (r['d00']==0).all())

    def test_stratification(self):
        s=summarize([-1]*6+[0]*24)
        self.assertEqual(s['mean'],-.2)
        self.assertEqual(s['low'],s['high'])
        self.assertEqual(len(s['omit_prompt']),15)
        self.assertEqual(s['omit_topic'][0],0)
        self.assertEqual(s['negative_topics'],1)

    def test_graded(self):
        from stage7_analysis import evidence
        a=summarize([-1]*3+[0]*27)
        r=evidence(a,"effect")
        self.assertTrue(r["material"])
        self.assertFalse(r["strict_sign_retained"])
        self.assertFalse(r["range_excludes_zero"])
        self.assertTrue(evidence(summarize([.1]*30),"modification")["material"])
        self.assertTrue(evidence(summarize([-.05]*30),"specificity")["material"])

    def test_quality(self):
        a=np.array((list(itertools.product([0,1],repeat=4))*2)[:30])
        r=transitions(*a.T)
        np.testing.assert_array_equal(r['selective_net'],(a[:,0]-a[:,1])*a[:,2]*a[:,3])
        self.assertEqual(r['net_10'][10],1)
        self.assertEqual(r['net_01'][5],-1)

    def test_allocation(self):
        z=packets.allocation(self.p)
        self.assertEqual(z,read(D/'private/allocation.json'))
        self.assertEqual((len(z['primary']),len(z['repeat'])),(40,4))
        z['primary'][0][0]=z['primary'][0][1]
        with self.assertRaises(ValueError):packets.validate_allocation(self.p,z)

    def test_blank_packet(self):
        # No scores or actual continuations. Verify public allowlist and exact whitespace.
        text='  '+ '  '.join(map(str,range(85)))+'  '
        rows=[packets.template(f'test{i}',dict(prompt_text='fixture'),text) for i in range(12)]
        self.assertEqual(rows[0]['first_80_word_text'],text.split('  80')[0])
        self.assertFalse(set(rows[0]) & {'seed','sample_id','prompt_id','model','condition','spec','record_id'})
        with tempfile.TemporaryDirectory() as d:
            packets.write_batch(Path(d)/'packet',rows)

    def test_small_gram(self):
        a=np.arange(8).reshape(2,4)
        b=np.arange(6).reshape(3,2)
        self.assertAlmostEqual(squared(a,b,2),np.linalg.norm(2*b@a)**2)
        with self.assertRaises(ValueError):squared(a,b.T,2)
        with self.assertRaises(ValueError):squared(a,b*np.nan,2)

    def test_no_torch(self):
        import subprocess
        code = ("import sys;sys.path.insert(0,'scripts');import stage7_runtime,stage7_norms,"
                "stage7_packets,stage7_analysis;assert 'torch' not in sys.modules")
        subprocess.run([sys.executable,'-B','-c',code],cwd=design.ROOT,check=True)

if __name__=='__main__':
    unittest.main()
