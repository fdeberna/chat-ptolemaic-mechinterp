"""Versioned technical-only adaptation of stage7_runtime.py. No production loop."""
import copy
import os
import time
from pathlib import Path
from run_layer_localization import (require, atomic, immutable, read, sha, no_hooks, check_cache_step,
                                    save_record, validate_output)
from run_stage7_confirmation import runtime_contract
from stage7a3_release import verify_lock, authorize, OUT, V, NAMES
from stage7_design import table, paths
from run_layer_localization import validate_record
import hashlib
from stage7_design import plan as build_plan, inventory as module_inventory, digest

def execute(out, plan, tokenizers, inventory):
    smoke = True
    require(out==OUT and plan['mode']=='technical' and
            read(V/'preflight_checks.json')['passed'] is True,'technical only')
    require(authorize(plan['mode'],verify_lock())==plan['approval_sha256'] and
            smoke==(plan['mode']=='technical'), 'authorization changed')
    expected=build_plan(smoke)
    require(plan['plan_id']==expected.pop('run_identifier') and
            all(plan[k]==v for k,v in expected.items()) and inventory==module_inventory()
            and plan['run_identifier']==digest({k:v for k,v in plan.items() if k!='run_identifier'}),
            'execution plan changed')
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
    smoke_dir = out/'smoke'
    if smoke:
        require(not smoke_dir.exists(), 'Smoke is one-shot; existing smoke directory must be reviewed')
        smoke_dir.mkdir()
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
        import json
        runtime=json.loads(json.dumps(runtime,default=lambda x: sorted(x) if isinstance(x,set) else str(x)))
        immutable(out/'runtime_lock.json',runtime_contract(runtime))
        atomic(out/f'runtime_{session}.json', runtime)
        runtime_sha256 = sha(out/f'runtime_{session}.json')
        gc = GenerationConfig.from_dict(copy.deepcopy(preset['generation_config']))
        require(gc.to_dict() == preset['generation_config'], 'Generation config changed')
        atomic(V/'runtime_validation.json',dict(stage='loaded',runtime_sha256=runtime_sha256,
            revision=snapshot.name,adapter_sha256=sha(adapter/'adapter_model.safetensors'),
            verified_modules=len(modules),nf4_double=True,compute='float16',lora='float32',
            sdpa=True,eval=True,frozen=True,scaling=2.0,one_based_mapping=True,
            matched_tokenization=True,generation_config=gc.to_dict(),gpu=runtime['gpu'],
            placement=runtime['placement'],gpu_bytes=runtime['gpu_total_bytes'],
            load_seconds=load_seconds,load_memory=load_memory,versions=runtime['versions']))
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
        mask_rows=[]
        @torch.inference_mode()
        def logits(s, audit=False):
            restored()
            with ablate_lora_blocks(model, inventory, s['disabled_layers']):
                check_mask(s)
                calls=[]
                handles=[]
                try:
                    if audit:
                        for name,m in modules.items():
                            handles.append(m.base_layer.register_forward_pre_hook(
                                lambda _,args,n=name: calls.append(n)))
                    output = model(**encoded(s), use_cache=False, logits_to_keep=1, return_dict=True)
                finally:
                    for handle in handles:
                        handle.remove()
                if audit:
                    require(sorted(calls)==sorted(modules),'base module coverage')
                    check_mask(s)
                    active=[n for n,m in modules.items() if not m.disable_adapters]
                    disabled=[n for n,m in modules.items() if m.disable_adapters]
                    mask_rows.append(dict(condition=s['condition'],active_blocks=s['active_layers'],
                        disabled_blocks=s['disabled_layers'],active_modules=len(active),
                        disabled_modules=len(disabled),base_projections_called=len(calls),
                        exact_projection_sets=True,scale_preserved=True,
                        disabled_paths_sha256=digest(sorted(disabled)),passed=True))
                    table(V/'mask_validation.csv',mask_rows)
                result = output.logits.detach().float().cpu()
                del output
            restored()
            require(torch.isfinite(result).all(), 'Nonfinite logits')
            return result
        checks = []
        def compare(label, a, b):
            row = {'check': label, 'exact': torch.equal(a, b),
                   'max_abs': float((a-b).abs().max()), 'atol': 1e-5, 'rtol': 1e-5,
                   'passed': bool(torch.allclose(a, b, atol=1e-5, rtol=1e-5))}
            checks.append(row)
            require(row['passed'], f'Numerical check failed: {row}')
        first_pid = plan['records'][0]['prompt_id']
        selected = {s['condition']: s for s in plan['records']
                    if s['prompt_id'] == first_pid and s['sample_id'] == 0}
        if smoke:
            # Forward-only A->B->A checks; no extra generated answers.
            all_logits = {name: logits(s,True) for name, s in selected.items()}
            require(len(mask_rows)==16,'mask count')
            with torch.inference_mode():
                raw = model(**encoded(selected['intact']), use_cache=False, logits_to_keep=1)
                direct = raw.logits.detach().float().cpu()
                del raw
            compare('empty mask versus intact', all_logits['intact'], direct)
            before = adapter_state(model, modules)
            try:
                with model.disable_adapter(), torch.inference_mode():
                    raw = model(**encoded(selected['base']), use_cache=False, logits_to_keep=1)
                    global_base = raw.logits.detach().float().cpu()
                    del raw
            finally:
                for name, p in model.named_parameters():
                    p.requires_grad_(before['requires_grad'][name])
            restored()
            compare('all disabled versus global base', all_logits['base'], global_base)
            atomic(V/'endpoint_equivalence.json',dict(checks=checks,passed=True))
            start_only=logits(selected['candidate_only'])
            removed=logits(selected['candidate_removed'])
            again=logits(selected['candidate_only'])
            compare('candidate_only -> candidate_removed -> candidate_only',start_only,again)
            compare('candidate_removed reentry',all_logits['candidate_removed'],removed)
            class ForcedException(Exception):
                pass
            try:
                with ablate_lora_blocks(model, inventory, selected['candidate_removed']['disabled_layers']):
                    check_mask(selected['candidate_removed'])
                    raise ForcedException()
            except ForcedException:
                pass
            restored()
            compare('exception restored intact', all_logits['intact'], logits(selected['intact']))
            require(weight_digest()==original,'adapter factors changed during mask checks')
            atomic(V/'restoration_checks.json',dict(normal=True,exception=True,checks=checks[2:],
                no_hooks=True,scaling_unchanged=True,initial_factor_sha256=original,
                post_masks_factor_sha256=weight_digest()))
            atomic(smoke_dir/'mask_validation.json', {'passed': True, 'masks_exercised': list(selected),
                'checks': checks, 'normal_and_exception_restoration': True, 'runtime_layer_mapping': True,
                'no_leftover_hooks': True, 'generated_answers': 0})
            print('PASS all 16 masks and numerical restoration checks', flush=True)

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
                     runtime_source=str(out/f'runtime_{session}.json'), origin='smoke' if smoke else 'full',
                     runtime_sha256=runtime_sha256,
                     disabled_modules=[row['expected_peft_module_path'] for row in inventory
                                       if int(row['saved_layer']) in s['disabled_layers']],
                     cache_trace=trace, adapter_restored=True, hooks_removed=True)
            validate_output(r, s, gc.to_dict(), tok)
            print(f'GENERATED {s["condition"]} {s["prompt_id"]}/{s["sample_id"]}: '
                  f'{len(tokens)} tokens, {elapsed:.2f}s', flush=True)
            return r
        validation_peak=memory()
        saved={}
        stats=[]
        for name in (*NAMES,'candidate_only'):
            s=selected[name]
            tok=tokenizers['base' if name=='base' else 'lora']
            target=smoke_dir if name not in saved else out/'repeat'
            sealed=save_record(target,generate(s),s,plan,tok)
            path=target/'conditions'/(s['record_id']+'.json')
            row=read(path)
            validate_record(row,s,plan,tok)
            require(row==sealed and row['origin']=='smoke' and row['adapter_restored']
                    and row['hooks_removed'] and sha(row['runtime_source'])==row['runtime_sha256'],
                    'technical round trip')
            trace=[]
            for item in row['cache_trace']:
                check_cache_step(trace,item['cache_length'],item['tokens'],len(s['input_ids']))
                trace.append(item)
            require(len(trace)==row['generated_tokens'],'coverage')
            if name in saved:
                require(saved[name]==row['generated_token_ids'],'token replay mismatch')
            stats.append(dict(condition=name,repeat=name in saved,first_cache_length=trace[0]['cache_length'],
                tokens=len(trace),seed=s['sample_seed'],token_sha256=digest(row['generated_token_ids']),
                record_sha256=row['record_sha256'],path=str(path),runtime_seconds=row['runtime_seconds'],
                peak=row['resources'],mask_and_cache_checked_every_step=True))
            saved[name]=row['generated_token_ids']
            atomic(V/'cache_and_replay_checks.json',dict(executions=stats,
                replay_identical=len(stats)==7,all_fresh=True))
        restored()
        final=weight_digest()
        require(final==original,'adapter weights changed')
        restoration=read(V/'restoration_checks.json')
        atomic(V/'restoration_checks.json',dict(restoration,final_factor_sha256=final,
               post_generation_restored=True,passed=True))
        report=read(V/'runtime_validation.json')
        total=time.perf_counter()-tick
        peaks=[load_memory]+[r['peak'] for r in stats]
        atomic(V/'runtime_validation.json',dict(report,stage='completed',elapsed_seconds=total,
            peak_allocated_bytes=max(m['peak_allocated_bytes'] for m in peaks+[validation_peak]),
            peak_reserved_bytes=max(m['peak_reserved_bytes'] for m in peaks+[validation_peak]),
            validation_peak=validation_peak,passed=True))
        atomic(out/'completion.json',dict(passed=True,mode='technical',records=len(stats),
            conditions=list(NAMES),lock_sha256=plan['lock_sha256'],run_identifier=plan['run_identifier'],
            elapsed_seconds=total))
    except Exception:
        atomic(out/f'failure_{session}.json', {'traceback': traceback.format_exc(), 'smoke': smoke,
                                              'elapsed_seconds': time.perf_counter()-tick, **memory()})
        raise
    finally:
        atomic(out/f'resources_{session}.json', {'smoke': smoke, 'elapsed_seconds': time.perf_counter()-tick,
                                                **memory()})
