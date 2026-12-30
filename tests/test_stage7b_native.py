"""Tiny CPU Qwen2 and real PEFT, substituting only inventory type/size checks."""
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import torch
from transformers import Qwen2Config, Qwen2ForCausalLM
from peft import LoraConfig, get_peft_model
from stage7_design import inventory
from stage7b_native import Runner, CleanupProbe, KEYS, archive, diagnostics, interaction, masks, carrier
from run_stage7b import fixture, prepare, schedule, compare


class TestNative(unittest.TestCase):
    def test_inputs(self):
        prompts = prepare(True)[2]
        self.assertEqual(len(prompts),1)
        ids = prompts[0][1]
        with self.assertRaises(RuntimeError):
            fixture(ids,[dict(input_ids=ids,prompt_text='different')])
        with self.assertRaises(RuntimeError):
            fixture(ids[:-1],[])
        self.assertEqual(len(schedule(True)),20)
        self.assertEqual(15*len(schedule(False)),240)
        self.assertEqual([28-len(masks(k)) for k in KEYS],[0,21,3,24,4,25,7,28])
        self.assertEqual(masks('101'),[5,6,7])

    def test_eta(self):
        x = torch.tensor([3.,4.])
        for v,expected in [(x,0),(-x,1),(x*0,1),(2*x,1/3)]:
            self.assertAlmostEqual(interaction(x,v)['eta'],expected)
        for t in [0.,1e-15]:
            self.assertIsNone(interaction(t*x,t*x)['eta'])
        for _ in range(20):
            r = interaction(torch.randn(7),torch.randn(7))
            self.assertTrue(0<=r['eta']<=1 and abs(r['eta_squared_error'])<1e-12)

    def test_cpu(self):
        torch.set_num_threads(1)
        torch.manual_seed(8)
        model = Qwen2ForCausalLM(Qwen2Config(hidden_size=16,num_attention_heads=2,num_key_value_heads=2,
            num_hidden_layers=28,vocab_size=40,intermediate_size=32))
        inv = inventory()
        model = get_peft_model(model,LoraConfig(r=2,lora_alpha=4,init_lora_weights=False,
            target_modules=sorted({r['projection'] for r in inv}))).eval().requires_grad_(False)
        def validate(m,rows):
            return {r['expected_peft_module_path']:m.get_submodule(r['expected_peft_module_path']) for r in rows}
        with patch('ptolemaic_mechinterp.interventions.lora_ablation.validate_ablation_inventory',validate), \
                tempfile.TemporaryDirectory() as tmp:
            runner = Runner(model,inv,validate)
            ids = [1,3,2,7]
            states = {}
            for mode,k in schedule(True):
                donor = states[k[:2]+'0']['7'] if mode.startswith('patch') else None
                data,row = runner.run(ids,k if donor is None else carrier(k),donor)
                self.assertEqual(row['calls']['base'],196)
                self.assertTrue(torch.equal(data.pop('input8'),data['7']))
                if mode=='natural':
                    states[k] = data
                    self.assertTrue(data['4'].equal(states[k[0]+'00']['4']))
                    self.assertTrue(data['7'].equal(states[k[:2]+'0']['7']))
                    self.assertFalse(data['28'].equal(data['norm']))
                else:
                    compare(Path(tmp)/'comparison.csv',k,data,states[k])
            self.assertFalse(states['000']['7'].equal(states['010']['7']))
            diagnostics(states)
            archive(Path(tmp)/'data.safetensors',states)
            x = states['000']['7']
            for bad in [x[:,:1],x.half()]:
                with self.assertRaises(ValueError):
                    runner.run(ids,'010',bad)
                runner.clean()
            with self.assertRaises(CleanupProbe):
                runner.run(ids,'000',x,True)
            runner.clean()


if __name__=='__main__':
    unittest.main()
