"""Native cache-free Qwen2 endpoint measurements. Run from the repository root."""
from collections import Counter
from contextlib import ExitStack
import hashlib
import math
from pathlib import Path
import sys
from time import perf_counter as clock

import torch
from safetensors.torch import save_file, load_file
from ptolemaic_mechinterp.interventions.lora_ablation import (
    adapter_state, ablate_lora_blocks, validate_ablation_inventory)

DESIGN = Path('results/activation_mechanisms/stage7b1a_design_20261229_114154')
sys.path.insert(0, str(DESIGN.resolve()))
from boundary import disabled, replace7, metrics, kl

KEYS = [format(i, '03b') for i in range(8)]
RAW = ['4'] + list(map(str, range(7, 29)))
FLOOR = 1e-12


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def masks(key):
    check(key in KEYS, 'invalid mask')
    return disabled(*map(int, key))


def carrier(key):
    return key[0] + str(1-int(key[1])) + key[2]


def interaction(u, v):
    u, v = u.double(), v.double()
    m, n, cosine = metrics(u, v)
    distance = (v-u).norm().item()
    eta = distance/(m+n) if m+n > FLOOR else None
    residual = None
    if eta is not None:
        check(0 <= eta <= 1+1e-12, 'eta range')
        eta = min(eta, 1.)
    if cosine is not None:
        r = n/m
        rhs = (1+r*r-2*r*cosine)/(1+r)**2
        residual = eta**2-rhs
        check(abs(residual) <= 1e-12+1e-10*abs(rhs), 'eta identity')
    return dict(u=m, v=n, cosine=cosine, interaction_norm=distance,
                eta=eta, eta_squared_error=residual)


def diagnostics(states):
    result = {}
    for name in RAW + ['norm', 'logits']:
        y = {k: s[name].double() for k,s in states.items()}
        d = {}
        row = result[name] = {}
        for a in '01':
            for b in '01':
                off, on = y[a+'0'+b], y[a+'1'+b]
                delta = d[a+b] = on-off
                detail = row[a+b] = {}
                for view, sl in [('full', slice(None)), ('last', -1)]:
                    ref = off[:,sl].norm().item()
                    size = delta[:,sl].norm().item()
                    detail[view] = dict(norm=size, relative=size/ref if ref>FLOOR else None)
                detail['positions'] = delta.norm(dim=-1).flatten().tolist()
                if name == 'logits':
                    detail['kl'] = kl(off.flatten(), on.flatten())
                    detail['kl_warning'] = detail['kl'] < -1e-10
                    detail['centered_norm'] = (delta-delta.mean()).norm().item()
            u, v = d[a+'0'], d[a+'1']
            alt = (y[a+'11']-y[a+'10'])-(y[a+'01']-y[a+'00'])
            check(torch.equal(v-u, alt), 'CB rearrangement '+name)
            if name in ('4','7'):
                check(torch.equal(u,v), 'upstream CB')
            row['CB'+a] = dict(full=interaction(u,v), last=interaction(u[:,-1],v[:,-1]),
                                exact_rearrangement=True)
            if name == 'logits':
                row['CB'+a]['centered'] = interaction(u-u.mean(), v-v.mean())
        if name == '7':
            u,v = d['00'],d['10']
            check(torch.equal(v-u,(y['110']-y['010'])-(y['100']-y['000'])), 'AC rearrangement')
            row['AC'] = dict(full=interaction(u,v), last=interaction(u[:,-1],v[:,-1]),
                             exact_rearrangement=True)
        if name == 'logits':
            for b in '01':
                u,v = d['0'+b],d['1'+b]
                row['centered_AC'+b] = interaction(u-u.mean(), v-v.mean())
    return result


def archive(path, states):
    tensors = {k+'.'+name: (x.float() if name=='logits' else x).contiguous()
               for k,s in states.items() for name,x in s.items()}
    start = clock()
    save_file(tensors, str(path))
    written = clock()
    copy = load_file(str(path))
    check(copy.keys()==tensors.keys() and all(copy[k].dtype==x.dtype and torch.equal(copy[k],x)
          for k,x in tensors.items()), 'round trip')
    return dict(write_s=written-start, reload_verify_s=clock()-written,
                payload=sum(t.nbytes for t in tensors.values()), file_bytes=path.stat().st_size,
                sha256=sha(path))


class CleanupProbe(Exception):
    pass


class Runner:
    def __init__(self, model, inventory, validator=validate_ablation_inventory):
        self.model, self.inventory = model, inventory
        self.modules = validator(model, inventory)
        self.decoder = model.get_base_model().model
        self.device = next(model.parameters()).device
        self.initial = adapter_state(model,self.modules)
        check(len(self.decoder.layers)==28 and len(self.modules)==196, 'coverage')
        check(not any(m.disable_adapters for m in self.modules.values()), 'disabled at load')
        for r in inventory:
            layer = self.decoder.layers[int(r['saved_layer'])-1]
            check(layer.get_submodule(r['base_module_path'].split('.',3)[3]) is
                  self.modules[r['expected_peft_module_path']], 'layer mapping')
        self.clean()

    def clean(self):
        check(self.initial == adapter_state(self.model,self.modules), 'adapter state')
        check(not any(p.requires_grad for p in self.model.parameters()), 'trainable')
        for m in self.model.modules():
            check(not (m.training or m._forward_hooks or m._forward_pre_hooks), 'mode or stale hooks')
            check(getattr(m,'past_key_values',None) is None, 'stale cache')

    def digest(self):
        digest = hashlib.sha256()
        for name,m in sorted(self.modules.items()):
            for factors in (m.lora_A,m.lora_B):
                digest.update(name.encode())
                digest.update(factors['default'].weight.detach().cpu().numpy().tobytes())
        return digest.hexdigest()

    @torch.inference_mode()
    def run(self, ids, key, saved=None, probe=False):
        model, device, decoder = self.model,self.device,self.decoder
        sync = torch.cuda.synchronize if device.type=='cuda' else lambda: None
        off = masks(key)
        x = torch.tensor([ids],dtype=torch.long,device=device)
        positions = torch.arange(len(ids),device=device)
        inputs = dict(input_ids=x, attention_mask=torch.ones_like(x), position_ids=positions[None],
                      cache_position=positions)
        original = {k:v.clone() for k,v in inputs.items()}
        counts, wanted, data = Counter(), {}, {}
        shape = (1,len(ids),model.config.hidden_size)
        native = decoder.embed_tokens.weight.dtype

        def capture(label,t):
            check(label not in data and isinstance(t,torch.Tensor) and t.shape==shape and
                  t.dtype==native and t.device==device, 'boundary contract '+label)
            data[label] = t.detach().to('cpu',copy=True)

        def observe(i):
            def post(module,args,kwargs,out):
                check(kwargs['past_key_values'] is None and kwargs['use_cache'] is False,'cache')
                counts['decoder',i] += 1
                if str(i) in RAW:
                    capture(str(i),out)
            return post

        self.clean()
        try:
            with ablate_lora_blocks(model,self.inventory,off), ExitStack() as stack:
                if saved is not None:
                    stack.enter_context(replace7(decoder.layers,saved.to(device)))
                def hook(handle):
                    stack.callback(handle.remove)
                for i,layer in enumerate(decoder.layers,1):
                    wanted['decoder',i] = 1
                    hook(layer.register_forward_hook(observe(i),with_kwargs=True))
                hook(decoder.layers[7].register_forward_pre_hook(lambda m,args:capture('input8',args[0])))
                hook(decoder.norm.register_forward_hook(lambda m,args,out:capture('norm',out)))
                def head(module,args,out):
                    check('logits' not in data and out.dtype==native and out.device==device,
                          'head contract')
                    data['logits'] = out.detach().to('cpu',copy=True)
                hook(model.get_base_model().lm_head.register_forward_hook(head))
                for r in self.inventory:
                    name = r['expected_peft_module_path']
                    m = self.modules[name]
                    active = int(r['saved_layer']) not in off
                    check(m.disable_adapters != active, 'mask '+name)
                    for kind,branch in [('base',m.base_layer),('A',m.lora_A['default']),('B',m.lora_B['default'])]:
                        wanted[kind,name] = int(kind=='base' or active)
                        hook(branch.register_forward_hook(
                            lambda m,args,out,k=(kind,name): counts.update([k])))
                if probe:
                    raise CleanupProbe
                sync()
                start = clock()
                output = model(**inputs,use_cache=False,past_key_values=None,return_dict=True,logits_to_keep=1)
                sync()
                elapsed = clock()-start
                check(output.past_key_values is None and output.logits.shape==(1,1,model.config.vocab_size)
                      and output.logits.dtype==native, 'output contract')
                check(torch.equal(data['logits'],output.logits.cpu()),'head output')
                check(all(torch.equal(inputs[k],v) for k,v in original.items()), 'mutated input')
                check(all(counts[k]==v for k,v in wanted.items()), 'call counts '+str(counts-Counter(wanted)))
                check(set(data)==set(RAW+['norm','input8','logits']), 'coverage')
                check(all(torch.isfinite(t).all() for t in data.values()), 'nonfinite')
        finally:
            self.clean()
        totals = {kind:sum(n for (k,_),n in counts.items() if k==kind)
                  for kind in ('base','A','B','decoder')}
        return data, dict(forward_s=elapsed,mask=key,calls=totals,each_module_verified=True,
                          clean=True,finite=True,cache=False,inputs_unchanged=True,
                          norm_calls=1, input8_pre_hook_calls=1,
                          bytes={k:t.nbytes for k,t in data.items()})
