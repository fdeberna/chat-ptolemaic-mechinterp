"""Scoped LoRA phase schedules around the unchanged causal model forward."""
from contextlib import contextmanager
import hashlib
import random
import numpy as np
import torch
from .lora_ablation import ablate_lora_blocks, adapter_state, validate_ablation_inventory

SCHEDULES = {'constant_off': (False, False), 'constant_on': (True, True),
             'prompt_only': (True, False), 'decode_only': (False, True)}

def cache_signature(cache):
    if cache is None:
        return None
    return [(id(layer.keys), id(layer.values), tuple(layer.keys.shape),
             tuple(layer.values.shape), layer.keys.data_ptr(), layer.values.data_ptr())
            if getattr(layer, 'is_initialized', False) else None for layer in cache.layers]

@contextmanager
def timed_early_adapters(model, inventory, schedule, prompt_length):
    modules = validate_ablation_inventory(model, inventory)
    before = adapter_state(model, modules)
    early = [row['expected_peft_module_path'] for row in inventory if int(row['saved_layer']) <= 7]
    later = [name for name in modules if name not in early]
    assert len(early) == 49 and len(later) == 147
    lm = model.get_base_model()
    assert not any(m._forward_hooks or m._forward_pre_hooks for m in lm.modules()), 'Unexpected hooks'
    record = {'schedule': schedule, 'trace': [], 'switches': [], 'first_logit_sha256': None}
    state = {'cache': None, 'signature': None, 'enabled': False, 'length': 0}
    handles = []
    def pre(module, args, kwargs):
        assert not args, 'Expected named generate inputs'
        tokens = kwargs['input_ids']; n = tokens.shape[1]; step = len(record['trace'])
        cache = kwargs.get('past_key_values'); length = 0 if cache is None else cache.get_seq_length()
        assert length == state['length']
        assert n == (prompt_length if step == 0 else 1)
        if step:
            assert cache is state['cache'] and cache_signature(cache) == state['signature']
        positions = kwargs['cache_position'].tolist()
        assert positions == list(range(length, length+n))
        enabled = SCHEDULES[schedule][0 if step == 0 else 1]
        if enabled != state['enabled']:
            cpu = torch.get_rng_state(); gpu = torch.cuda.get_rng_state(); py = random.getstate(); npstate = np.random.get_state()
            signature = cache_signature(cache)
            for name in early:
                modules[name].enable_adapters(enabled)
            # PEFT public enable can restore trainable flags; forward remains frozen.
            for p in model.parameters(): p.requires_grad_(False)
            assert torch.equal(cpu, torch.get_rng_state()) and torch.equal(gpu, torch.cuda.get_rng_state())
            assert py == random.getstate()
            current = np.random.get_state()
            assert current[0] == npstate[0] and np.array_equal(current[1], npstate[1]) and current[2:] == npstate[2:]
            assert cache_signature(cache) == signature
            record['switches'].append(dict(before_forward=step,early_on=enabled,cache_length=length,rng_unchanged=True,cache_storage_unchanged=True))
            state['enabled'] = enabled
        assert all(modules[name].disable_adapters == (not enabled) for name in early)
        assert all(modules[name].disable_adapters for name in later)
        assert all(modules[name].scaling == before['modules'][name]['scaling'] for name in modules)
        assert not any(p.requires_grad for p in model.parameters())
        record['trace'].append(dict(forward_index=step,phase='prefill' if step==0 else 'decode',input_tokens=n,
            input_token_id=None if step==0 else int(tokens[0,0]),cache_length_before=length,early_active=49 if enabled else 0,later_active=0))
    def post(module, args, kwargs, output):
        cache = output.past_key_values; row = record['trace'][-1]
        expected = row['cache_length_before'] + row['input_tokens']
        assert cache is not None and cache.get_seq_length() == expected and len(cache.layers)==28
        assert all(layer.get_seq_length()==expected for layer in cache.layers)
        if state['cache'] is not None: assert cache is state['cache']
        row['cache_length_after'] = expected
        if row['forward_index']==0:
            logits = output.logits[0,-1].detach().float().cpu().contiguous()
            assert torch.isfinite(logits).all()
            record['first_logit_sha256'] = hashlib.sha256(logits.numpy().tobytes()).hexdigest()
        state.update(cache=cache,signature=cache_signature(cache),length=expected)
    try:
        # Selecting all modules ensures the existing controller restores even early toggles.
        with ablate_lora_blocks(model, inventory, list(range(1,29))):
            handles.append(lm.register_forward_pre_hook(pre, with_kwargs=True))
            handles.append(lm.register_forward_hook(post, with_kwargs=True))
            try:
                yield record
            finally:
                for handle in handles: handle.remove()
    finally:
        for handle in handles: handle.remove()
        state['cache'] = None; state['signature'] = None
        assert adapter_state(model, modules) == before
        assert not any(m._forward_hooks or m._forward_pre_hooks for m in lm.modules())
        record['restored'] = True
