"""Production adaptation of stage7a3_runtime. No fixture, replay, or extra forwards."""
import copy
import hashlib
import json
import os
import time
from pathlib import Path

from run_layer_localization import (atomic, immutable, read, require, sha, no_hooks,
                                    check_cache_step, validate_output, save_record)
from run_stage7_confirmation import runtime_contract
from stage7a4_release import OUT, V, check_runtime, released


def execute(plan, saved, stopping, log):
    # Recheck the binding immediately before entering the sole model session.
    approved,tokenizers,inventory=released(full=False)
    require(approved==plan and plan['mode']=='production','execution binding')
    out=OUT
    if stopping():
        return
    # Loader settings copied exactly from the validated run_ablation_confirmation.py.
    import random
    import resource
    import traceback
    import numpy as np
    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, BitsAndBytesConfig, GenerationConfig
    from ptolemaic_mechinterp.interventions.lora_ablation import (
        ablate_lora_blocks, adapter_state, validate_ablation_inventory,
    )
    require(os.environ.get('CUDA_LAUNCH_BLOCKING') == '1', 'Set CUDA_LAUNCH_BLOCKING=1')
    require(torch.cuda.is_available(), 'GPU unavailable; no CPU/offload fallback')
    torch.set_num_threads(2)
    torch.set_num_interop_threads(2)
    preset = plan['preset']
    session = str(time.time_ns())
    tick = time.perf_counter()
    model = None
    def memory():
        return {'peak_allocated_bytes': torch.cuda.max_memory_allocated(),
                'peak_reserved_bytes': torch.cuda.max_memory_reserved(),
                'host_peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024}
    try:
        torch.cuda.reset_peak_memory_stats()
        load_start = time.perf_counter()
        adapter = Path(preset['adapter'])
        snapshot = Path.home()/('.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots/' + preset['revision'])
        quant = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                                  bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.float16)
        model = AutoModelForCausalLM.from_pretrained(snapshot, local_files_only=True,
            torch_dtype=torch.float16, quantization_config=quant, device_map={'': 0},
            attn_implementation='sdpa', low_cpu_mem_usage=True)
        model = PeftModel.from_pretrained(model, adapter, is_trainable=False, local_files_only=True)
        model.eval()
        for p in model.parameters():
            p.requires_grad_(False)
        torch.cuda.synchronize()
        load_seconds = time.perf_counter() - load_start
        load_memory = memory()
        require({str(p.device) for p in model.parameters()} == {'cuda:0'}, 'Unexpected placement')
        require(model.get_base_model().config._attn_implementation == 'sdpa', 'Attention changed')
        modules = validate_ablation_inventory(model, inventory)
        require(all(m.lora_A['default'].weight.dtype==m.lora_B['default'].weight.dtype==torch.float32
                    and m.base_layer.compute_dtype==torch.float16 for m in modules.values()),'runtime dtypes')
        require(len(model.get_base_model().model.layers)==28,'block count')
        require(all(m.base_layer.weight.quant_state.quant_type=='nf4' and
                    m.base_layer.weight.quant_state.nested and m.scaling=={'default':2.0}
                    for m in modules.values()),'quantization or scale')
        require(not any(m.training for m in model.modules()),'training mode')
        def weight_digest():
            h=hashlib.sha256()
            for name,m in sorted(modules.items()):
                for f in (m.lora_A,m.lora_B):
                    h.update(name.encode())
                    h.update(f['default'].weight.detach().cpu().contiguous().numpy().tobytes())
            return h.hexdigest()
        original=weight_digest()
        initial = adapter_state(model, modules)
        require(all(not v['disabled'] for v in initial['modules'].values()), 'Initial adapters disabled')
        for row in inventory:
            layer, suffix = int(row['saved_layer']), row['base_module_path'].split('.', 3)[3]
            require(model.get_base_model().model.layers[layer-1].get_submodule(suffix) is
                    modules[row['expected_peft_module_path']], 'Runtime layer mapping mismatch')
        no_hooks(model)
        runtime = {'gpu': torch.cuda.get_device_name(0), 'gpu_total_bytes': torch.cuda.get_device_properties(0).total_memory,
                   'load_seconds': load_seconds, 'load_memory': load_memory,
                   'model_config': model.get_base_model().config.to_dict(),
                   'adapter_config': json.loads(model.peft_config['default'].to_json_string())
                       if hasattr(model.peft_config['default'], 'to_json_string') else read(adapter/'adapter_config.json'),
                   'placement': sorted({str(p.device) for p in model.parameters()}),
                   'parameter_dtypes': sorted({str(p.dtype) for p in model.parameters()}),
                   'versions': preset['versions'], 'run_identifier': plan['run_identifier']}
        runtime.update(cuda_build=torch.version.cuda,capability=list(torch.cuda.get_device_capability()),
                       launch_blocking=os.environ['CUDA_LAUNCH_BLOCKING'])
        # Normalize config keys and sets before comparing serialized contracts.
        runtime=json.loads(json.dumps(runtime,default=lambda x: sorted(x) if isinstance(x,set) else str(x)))
        require(original==read(V/'restoration_checks.json')['final_factor_sha256'],'loaded factors changed')
        check_runtime(plan,runtime)
        immutable(out/'runtime_lock.json',runtime_contract(runtime))
        atomic(out/f'runtime_{session}.json', runtime)
        runtime_sha256 = sha(out/f'runtime_{session}.json')
        gc = GenerationConfig.from_dict(copy.deepcopy(preset['generation_config']))
        require(gc.to_dict() == preset['generation_config'], 'Generation config changed')
        def restored():
            require(adapter_state(model, modules) == initial, 'Adapter restoration failure')
            no_hooks(model)
        def check_mask(s):
            expected = {r['expected_peft_module_path'] for r in inventory
                        if int(r['saved_layer']) in s['disabled_layers']}
            require({n for n, m in modules.items() if m.disable_adapters} == expected, 'Runtime mask mismatch')
            require(sum(not m.disable_adapters for m in modules.values()) == s['active_module_count'], 'Active count')
            require(all(m.scaling == initial['modules'][n]['scaling'] for n, m in modules.items()), 'Scaling changed')
            require(not any(p.requires_grad for p in model.parameters()), 'Trainable parameters')
        def encoded(s):
            tok = tokenizers['base' if s['condition'] == 'base' else 'lora']
            e = {k: v.to('cuda:0') for k, v in tok(s['prompt_text'], return_tensors='pt').items()}
            require(e['input_ids'][0].tolist() == s['input_ids'], 'Runtime tokenization')
            return e
        @torch.inference_mode()
        def generate(s):
            restored()
            tok = tokenizers['base' if s['condition'] == 'base' else 'lora']
            e = encoded(s)
            trace = []
            # Observational hook only: verifies every call starts with an empty cache,
            # and the same condition remains active throughout cached decoding.
            def observe(module, args, kwargs):
                cache = kwargs.get('past_key_values')
                length = 0 if cache is None else cache.get_seq_length()
                n = kwargs['input_ids'].shape[1]
                check_cache_step(trace, length, n, len(s['input_ids']))
                check_mask(s)
                trace.append({'cache_length': length, 'tokens': n})
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            start = time.perf_counter()
            with ablate_lora_blocks(model, inventory, s['disabled_layers']):
                check_mask(s)
                handle = model.get_base_model().register_forward_pre_hook(observe, with_kwargs=True)
                try:
                    seed = s['sample_seed']
                    random.seed(seed)
                    np.random.seed(seed)
                    torch.manual_seed(seed)
                    torch.cuda.manual_seed_all(seed)
                    output = model.generate(**e, generation_config=copy.deepcopy(gc),
                        return_dict_in_generate=True, output_logits=False, output_scores=False, logits_to_keep=1)
                    tokens = output.sequences[0, len(s['input_ids']):].tolist()
                    del output
                finally:
                    handle.remove()
            torch.cuda.synchronize()
            elapsed = time.perf_counter() - start
            restored()
            require(len(trace) == len(tokens) and trace[0]['cache_length'] == 0, 'Cache trace coverage')
            r = {k: s[k] for k in ('prompt_id', 'sample_id', 'sample_seed', 'prompt_text', 'input_ids')}
            r.update(spec=s, run_identifier=plan['run_identifier'], active_layers=s['active_layers'],
                     disabled_saved_layers=s['disabled_layers'], generated_token_ids=tokens,
                     generated_tokens=len(tokens), continuation=tok.decode(tokens, skip_special_tokens=True),
                     stopping_reason='eos' if tokens[-1] == tok.eos_token_id else 'max_new_tokens',
                     generation_config=gc.to_dict(), runtime_seconds=elapsed, resources=memory(),
                     runtime_source=str(out/f'runtime_{session}.json'), origin='full',
                     runtime_sha256=runtime_sha256,
                     disabled_modules=[row['expected_peft_module_path'] for row in inventory
                                       if int(row['saved_layer']) in s['disabled_layers']],
                     cache_trace=trace, adapter_restored=True, hooks_removed=True)
            validate_output(r, s, gc.to_dict(), tok)
            return r

        log(f"GPU contract verified on {runtime['gpu']}, load {load_seconds:.1f}s, "
            f"load peak {load_memory['peak_allocated_bytes']/2**20:.0f} MiB")
        total=plan['expected_records']
        done=len(saved)
        started=done
        sweep_start=time.perf_counter()
        for s in plan['records']:
            if stopping():
                break
            if s['record_id'] in saved:
                continue
            tok=tokenizers['base' if s['condition']=='base' else 'lora']
            row=generate(s)
            row.update(factor_sha256=original,production_lock=plan['production_lock'],
                       authorization_sha256=plan['approval_sha256'],
                       technical_proof_sha256=plan['technical_proof_sha256'])
            save_record(out,row,s,plan,tok)
            done+=1
            now=time.perf_counter()
            eta=(now-sweep_start)*(total-done)/(done-started)
            peak=row['resources']['peak_allocated_bytes']/2**20
            log(f"{done}/{total} saved | {total-done} remaining | {100*done/total:.1f}% | "
                f"session elapsed {now-tick:.0f}s | ETA {eta/3600:.2f}h | "
                f"record {row['runtime_seconds']:.1f}s | GPU peak {peak:.0f} MiB")
        restored()
        if weight_digest()!=original:
            atomic(out/'runtime_violation.json',dict(session=session,reason='adapter weights changed'))
            raise ValueError('adapter weights changed')
    except BaseException as exc:
        atomic(out/f'failure_{session}.json',dict(type=type(exc).__name__,
               elapsed_seconds=time.perf_counter()-tick,
               locations=[(f.name,f.lineno) for f in traceback.extract_tb(exc.__traceback__)]))
        raise
    finally:
        atomic(out/f'resources_{session}.json',dict(elapsed_seconds=time.perf_counter()-tick,
               run_identifier=plan['run_identifier'],**memory()))
