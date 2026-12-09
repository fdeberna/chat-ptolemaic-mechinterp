"""CPU tests for sweep planning/reuse; GPU checks live in bounded smoke mode."""
import copy
import csv
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import unittest
from unittest.mock import patch

from ptolemaic_mechinterp.interventions import lora_ablation



def raises(exception, match=None):
    case = unittest.TestCase()
    return case.assertRaisesRegex(exception, match) if match else case.assertRaises(exception)


def parameterize(names, values):
    def decorate(function):
        def run():
            for value in values:
                args = value if ',' in names else (value,)
                with unittest.TestCase().subTest(parameters=value):
                    function(*args)
        return run
    return decorate


PATH = Path(__file__).resolve().parents[1] / 'scripts/run_layer_localization.py'
SPEC = importlib.util.spec_from_file_location('layer_sweep', PATH)
sweep = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sweep)


@parameterize('k', [0, 4, 7, 10, 14, 18, 22, 28])
def test_complements_and_boundaries(k):
    e, late = sweep.mask('E', k), sweep.mask('L', k)
    assert e['active_layers'] == late['disabled_layers']
    assert late['active_layers'] == e['disabled_layers']
    assert len(e['active_layers']) == k
    assert len(late['active_layers']) == 28-k
    assert set(e['active_layers']).isdisjoint(late['active_layers'])
    assert sorted(e['active_layers'] + late['active_layers']) == sweep.ALL


@parameterize('bad', [-1, 29, True, 7.0])
def test_invalid_cutoffs(bad):
    with raises(ValueError):
        sweep.mask('E', bad)


def test_inventory_counts_and_index_mapping():
    with sweep.INVENTORY.open() as stream:
        inventory = list(csv.DictReader(stream))
    masks = sweep.validate_masks(sweep.read(sweep.CONFIG), inventory)
    assert len(masks) == 14
    for mask in masks.values():
        assert mask['active_module_count'] + mask['disabled_module_count'] == 196
    assert masks['base']['disabled_module_count'] == 196
    assert masks['intact']['disabled_module_count'] == 0
    inventory[0]['block_index'] = '1'
    with raises(ValueError, match='Layer index'):
        sweep.validate_masks(sweep.read(sweep.CONFIG), inventory)


class Parameter:
    requires_grad = False

    def requires_grad_(self, flag):
        self.requires_grad = flag


class Module:
    def __init__(self, parameter):
        self.disable_adapters = False
        self.active_adapters = ['default']
        self.scaling = {'default': 2.0}
        self.merged_adapters = []
        self.training = False
        self.parameter = parameter

    def enable_adapters(self, enabled):
        self.disable_adapters = not enabled
        self.parameter.requires_grad_(enabled)  # Emulate PEFT's re-enable side effect.

    def set_adapter(self, adapters, inference_mode):
        self.active_adapters = adapters


@parameterize('exception', [False, True])
def test_actual_controller_restores_normal_and_exception(exception):
    parameters = {str(i): Parameter() for i in range(196)}
    modules = {name: Module(p) for name, p in parameters.items()}
    model = SimpleNamespace(named_parameters=lambda: parameters.items())
    inventory = [{'saved_layer': i//7+1, 'expected_peft_module_path': str(i)} for i in range(196)]
    before = lora_ablation.adapter_state(model, modules)
    patcher = patch.object(lora_ablation, 'validate_ablation_inventory', lambda *_: modules)
    patcher.start()
    try:
        with lora_ablation.ablate_lora_blocks(model, inventory, list(range(15, 29))):
            assert sum(m.disable_adapters for m in modules.values()) == 98
            if exception:
                raise RuntimeError('intentional')
    except RuntimeError as error:
        assert exception and str(error) == 'intentional'
    finally:
        patcher.stop()
    assert lora_ablation.adapter_state(model, modules) == before


class Tokenizer:
    def __len__(self):
        return 10

    def decode(self, tokens, skip_special_tokens):
        return 'answer'


def fixture_record():
    spec = {'condition': 'E7', 'prompt_id': 'p', 'sample_id': 0, 'sample_seed': 12,
            'prompt_text': 'prompt', 'input_ids': [1], **sweep.mask('E', 7),
            'record_id': 'record', 'historical_source': None}
    gc = {'max_new_tokens': 2, 'eos_token_id': 9}
    config = {'run_identifier': 'old', 'conditions': {'old_E7': spec['disabled_layers']},
              'token_policy': 'all prompt and cached tokens; fresh KV cache'}
    inventory = [{'saved_layer': i, 'expected_peft_module_path': f'm{i}'} for i in sweep.ALL]
    r = {k: spec[k] for k in ('prompt_id', 'sample_id', 'sample_seed', 'prompt_text', 'input_ids')}
    r.update(condition='old_E7', model='lora', run_identifier='old', generation_config=gc,
             disabled_saved_layers=spec['disabled_layers'], generated_token_ids=[2, 9],
             generated_tokens=2, continuation='answer', stopping_reason='eos', runtime_seconds=1,
             disabled_modules=[f'm{i}' for i in range(8, 29)], reused_condition_id=None)
    r['condition_id'] = sweep.digest({k: r[k] for k in
        ('run_identifier', 'condition', 'model', 'prompt_id', 'sample_id')})[:24]
    return r, spec, config, gc, inventory


@parameterize('field,value', [
    ('sample_seed', 13), ('sample_id', 1), ('prompt_text', 'other'), ('input_ids', [2]),
    ('disabled_saved_layers', [1]), ('generation_config', {}), ('condition_id', 'bad'),
    ('run_identifier', 'different'), ('disabled_modules', []), ('model', 'base'),
    ('generated_tokens', 1), ('generated_token_ids', [9, 2]), ('continuation', 'other'),
    ('stopping_reason', 'max_new_tokens'), ('reused_condition_id', 'unexpected'),
])
def test_exact_reuse_rejects_mismatches(field, value):
    r, spec, config, gc, inventory = fixture_record()
    sweep.validate_historical(r, spec, config, gc, Tokenizer(), inventory)
    r[field] = value
    with raises(ValueError):
        sweep.validate_historical(r, spec, config, gc, Tokenizer(), inventory)


def test_record_integrity_and_immutable_resume():
    import tempfile
    with tempfile.TemporaryDirectory() as directory:
        check_record_resume(Path(directory))


def check_record_resume(tmp_path):
    r, spec, _, gc, _ = fixture_record()
    plan = {'run_identifier': 'new', 'preset': {'generation_config': gc}}
    r.update(spec=spec, run_identifier='new', active_layers=spec['active_layers'])
    saved = sweep.save_record(tmp_path, r, spec, plan, Tokenizer())
    assert sweep.save_record(tmp_path, r, spec, plan, Tokenizer()) == saved
    changed = copy.deepcopy(saved)
    changed['sample_seed'] += 1
    with raises(ValueError, match='integrity'):
        sweep.validate_record(changed, spec, plan, Tokenizer())
    with raises(ValueError, match='identity'):
        sweep.validate_record(saved, {**spec, 'record_id': 'different'}, plan, Tokenizer())
    with raises(ValueError, match='Incompatible'):
        sweep.immutable(tmp_path/'conditions/record.json', {})


def test_hook_guard():
    clean = SimpleNamespace(_forward_hooks={}, _forward_pre_hooks={})
    model = SimpleNamespace(modules=lambda: [clean])
    sweep.no_hooks(model)
    clean._forward_pre_hooks[0] = object()
    with raises(ValueError, match='hooks'):
        sweep.no_hooks(model)


def test_no_cross_condition_cache_and_decode_continuity():
    sweep.check_cache_step([], 0, 5, 5)
    trace = [{'cache_length': 0, 'tokens': 5}]
    sweep.check_cache_step(trace, 5, 1, 5)
    with raises(ValueError, match='carryover'):
        sweep.check_cache_step([], 5, 5, 5)
    with raises(ValueError, match='discontinuity'):
        sweep.check_cache_step(trace, 6, 1, 5)
    with raises(ValueError, match='shape'):
        sweep.check_cache_step(trace, 5, 5, 5)


def test_identity_includes_mask_seed_and_prompt():
    _, spec, _, _, _ = fixture_record()
    original = sweep.digest(spec)
    for key, value in [('sample_seed', 99), ('prompt_text', 'changed'),
                       ('active_layers', [1]), ('disabled_layers', [2]), ('sample_id', 2)]:
        assert sweep.digest({**spec, key: value}) != original


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(unittest.FunctionTestCase(value, description=name)
        for name, value in globals().items() if name.startswith('test_'))


if __name__ == '__main__':
    unittest.main()
