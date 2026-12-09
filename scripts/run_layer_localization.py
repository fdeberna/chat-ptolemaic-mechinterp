"""Exploratory prefix/suffix sweep: explicit dry-run, bounded smoke, or full mode.

CPU planning validates historical provenance and tokenization without loading weights.
The mask controller and frozen generation protocol are reused unchanged.
"""
import argparse
import copy
import csv
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / 'results/adapter_ablation/layer_localization_stage2'
CONFIG = ROOT / 'configs/layer_localization_stage2.json'
PRESET = ROOT / 'configs/generation_reproduced_v1.json'
INVENTORY = ROOT / 'results/adapter_ablation/step1_inspection/module_inventory.csv'
CONTROLLER = ROOT / 'src/ptolemaic_mechinterp/interventions/lora_ablation.py'
SELECTION = ROOT / 'results/adapter_ablation/l1_7_reserved_confirmation/prompt_selection.json'
REVIEW = ROOT / ('results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110/'
                 'contextual_analysis_20261208/joined_annotations.jsonl')
ALL = list(range(1, 29))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_text())


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def atomic(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')
    tmp.replace(path)


def immutable(path, obj):
    if path.exists():
        require(read(path) == obj, f'Incompatible existing artifact: {path}')
    else:
        atomic(path, obj)


def mask(kind, k):
    require(type(k) is int and 0 <= k <= 28, 'Cutoff must be integer 0..28')
    require(kind in ('E', 'L'), 'Expected E or L')
    active = ALL[:k] if kind == 'E' else ALL[k:]
    return {'active_layers': active, 'disabled_layers': [x for x in ALL if x not in active]}


def validate_masks(config, inventory):
    expected = {'base': {'active_layers': [], 'disabled_layers': ALL},
                'intact': {'active_layers': ALL, 'disabled_layers': []}}
    for k in config['cutoffs']:
        for kind in ('E', 'L'):
            expected[f'{kind}{k}'] = mask(kind, k)
    require(config['conditions'] == expected, 'Explicit masks disagree with cutoffs')
    require(len(inventory) == 196, 'Expected 196 modules')
    require(len({r['expected_peft_module_path'] for r in inventory}) == 196, 'Duplicate modules')
    for layer in ALL:
        rows = [r for r in inventory if int(r['saved_layer']) == layer]
        require(len(rows) == 7, f'Expected 7 modules in L{layer}')
        for r in rows:
            require(int(r['block_index']) == layer - 1, 'Layer index mismatch')
            require(f'.layers.{layer-1}.' in r['expected_peft_module_path'], 'Module path mismatch')
    return {name: {**m, 'active_module_count': 7 * len(m['active_layers']),
                   'disabled_module_count': 7 * len(m['disabled_layers'])}
            for name, m in expected.items()}


def validate_output(r, spec, gc, tokenizer):
    for key in ('prompt_id', 'sample_id', 'sample_seed', 'prompt_text', 'input_ids'):
        require(r[key] == spec[key], f'Output differs: {key}')
    require(r['generation_config'] == gc, 'Generation config mismatch')
    require(r['disabled_saved_layers'] == spec['disabled_layers'], 'Disabled layers mismatch')
    tokens = r['generated_token_ids']
    require(isinstance(tokens, list) and 0 < len(tokens) <= gc['max_new_tokens'], 'Token count')
    vocab_size = len(tokenizer)
    require(all(type(t) is int and 0 <= t < vocab_size for t in tokens), 'Token IDs')
    require(r['generated_tokens'] == len(tokens), 'Token count mismatch')
    require(r['continuation'] == tokenizer.decode(tokens, skip_special_tokens=True), 'Decoded text')
    eos = gc['eos_token_id']
    require(eos not in tokens[:-1], 'Tokens after EOS')
    require(tokens[-1] == eos or len(tokens) == gc['max_new_tokens'], 'Unexpected stopping')
    require(r['stopping_reason'] == ('eos' if tokens[-1] == eos else 'max_new_tokens'), 'Stop reason')
    require(r['runtime_seconds'] >= 0, 'Invalid timing')


def validate_historical(r, spec, config, gc, tokenizer, inventory):
    validate_output(r, spec, gc, tokenizer)
    require(r['run_identifier'] == config['run_identifier'], 'Historical run mismatch')
    require(config['conditions'][r['condition']] == spec['disabled_layers'], 'Historical mask')
    require(config['token_policy'] == 'all prompt and cached tokens; fresh KV cache', 'Token scope')
    identity = {k: r[k] for k in ('run_identifier', 'condition', 'model', 'prompt_id', 'sample_id')}
    require(r['condition_id'] == digest(identity)[:24], 'Historical ID mismatch')
    require(r['model'] == ('base' if not spec['active_layers'] else 'lora'), 'Model label')
    require(r['reused_condition_id'] is None, 'Unexpected historical reuse chain')
    expected = [x['expected_peft_module_path'] for x in inventory
                if int(x['saved_layer']) in spec['disabled_layers']]
    require(r['disabled_modules'] == expected, 'Historical module mask')


def build_plan(config_path=CONFIG):
    # Import tokenizer/config only: no model construction or CUDA call in dry-run.
    from transformers import AutoTokenizer, GenerationConfig
    config, preset, selection = read(config_path), read(PRESET), read(SELECTION)
    require({p: importlib.metadata.version(p) for p in preset['versions']} == preset['versions'],
            'Pinned package versions differ')
    with INVENTORY.open() as stream:
        inventory = list(csv.DictReader(stream))
    conditions = validate_masks(config, inventory)
    gc = GenerationConfig.from_dict(copy.deepcopy(preset['generation_config'])).to_dict()
    require(gc == preset['generation_config'], 'Effective generation config changed')
    require(sha(CONTROLLER) == sha(ROOT / 'results/adapter_ablation/step2_validation/lora_ablation.py'),
            'Controller differs from numerically validated version')
    require(sha(selection['partition_source']) == selection['partition_sha256'], 'Partition changed')
    require(sha(selection['metadata_source']) == selection['metadata_source_sha256'], 'Metadata changed')
    snapshot = Path.home() / ('.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots/'
                             + preset['revision'])
    adapter = Path(preset['adapter'])
    for p in (adapter/'adapter_model.safetensors', adapter/'adapter_config.json', adapter/'tokenizer.json',
              snapshot/'generation_config.json'):
        require(sha(p) == preset['source_hashes'][str(p)], f'Pinned source changed: {p}')
    tokenizers = {}
    for name, path in [('base', snapshot), ('lora', adapter)]:
        tok = AutoTokenizer.from_pretrained(path, use_fast=True, local_files_only=True)
        if tok.pad_token is None:
            tok.pad_token = tok.eos_token
        require(tok.eos_token_id == tok.pad_token_id == 151643, 'Special tokens changed')
        tokenizers[name] = tok
    source_paths = [Path(__file__), Path(config_path), PRESET, INVENTORY, CONTROLLER, SELECTION, REVIEW,
                    ROOT/'tests/test_layer_localization.py',
                    ROOT/'results/adapter_ablation/step2_validation/validation_results.json']
    for folder in (adapter, snapshot):
        source_paths.extend(folder/p for p in ('config.json', 'adapter_config.json', 'tokenizer.json',
                            'tokenizer_config.json', 'special_tokens_map.json', 'generation_config.json')
                            if (folder/p).exists())
    reviewed = {}
    for line in REVIEW.read_text().splitlines():
        row = json.loads(line)
        key = row['condition_key']
        reviewed[(key['source_root'], key['source_generation_identity']['condition_id'])] = row
    sources = {str(p): sha(p) for p in source_paths}
    prior = {}
    for name in ('l1_7_reserved_confirmation', 'l1_7_only_followup'):
        folder = ROOT/'results/adapter_ablation'/name
        old = read(folder/'experiment_config.json')
        body = {k: v for k, v in old.items() if k != 'run_identifier'}
        require(digest(body) == old['run_identifier'], 'Historical config identifier')
        require(old['preset_sha256'] == sha(PRESET), 'Historical protocol mismatch')
        require(old['selection'] == selection, 'Historical prompt selection differs')
        for path, h in old['sources'].items():
            require(sha(path) == h, f'Historical source changed: {path}')
            sources[path] = h
        for p in (folder/'experiment_config.json', folder/'effective_generation_config.json',
                  folder/'generations.jsonl'):
            sources[str(p)] = sha(p)
        require(read(folder/'effective_generation_config.json') == gc, 'Historical effective config')
        aggregate = {r['condition_id']: r for r in
                     map(json.loads, (folder/'generations.jsonl').read_text().splitlines())}
        for p in sorted((folder/'conditions').glob('*.json')):
            r = read(p)
            require(aggregate[r['condition_id']] == r, 'Aggregate/source record disagreement')
            key = (r['condition'], r['prompt_id'], r['sample_id'])
            require(key not in prior, 'Duplicate historical key')
            prior[key] = (r, old, p)
    reuse_names = {'base': 'base', 'intact': 'intact_lora', 'E7': 'only_L1_7', 'L7': 'ablate_L1_7'}
    specs = []
    for name, m in conditions.items():
        for prompt in selection['prompts']:
            for sample in prompt['samples']:
                require(sample['sample_id'] in (0, 1, 2), 'Unexpected realization')
                seed = int.from_bytes(hashlib.sha256(
                    f'{sample["seed"]}|{sample["prompt_file"]}|{sample["prompt_id"]}|{sample["sample_id"]}'
                    .encode()).digest()[:8], 'big') % 2**31
                require(seed == sample['sample_seed'] and sample['seed'] == preset['seed_policy']['base_seed'],
                        'Seed derivation mismatch')
                require(sample['prompt'] == prompt['prompt'], 'Prompt text mismatch')
                ids = tokenizers['base'](prompt['prompt'])['input_ids']
                require(ids == tokenizers['lora'](prompt['prompt'])['input_ids'], 'Tokenizer disagreement')
                spec = dict(condition=name, prompt_id=prompt['prompt_id'], sample_id=sample['sample_id'],
                            sample_seed=seed, prompt_text=prompt['prompt'], input_ids=ids, **m,
                            historical_source=None)
                if name in reuse_names:
                    r, old, path = prior[(reuse_names[name], spec['prompt_id'], spec['sample_id'])]
                    tok = tokenizers['base' if name == 'base' else 'lora']
                    validate_historical(r, spec, old, gc, tok, inventory)
                    review = reviewed[(str(path.parent.parent.relative_to(ROOT)), r['condition_id'])]
                    require(review['annotation']['full_continuation'] == r['continuation'] and
                            review['annotation']['prompt_context'] == spec['prompt_text'] and
                            int(review['condition_key']['sample_seed']) == seed, 'Corrected review mismatch')
                    spec['historical_source'] = {'path': str(path), 'sha256': sha(path),
                                                'condition_id': r['condition_id'],
                                                'run_identifier': r['run_identifier']}
                specs.append(spec)
    require(len(specs) == 336 and len({(s['condition'], s['prompt_id'], s['sample_id']) for s in specs}) == 336,
            'Expected 14 x 8 x 3 unique records')
    body = dict(schema_version=1, purpose='exploratory discovery; no semantic labels',
                config=config, preset=preset, sources=sources, records=specs)
    run_id = digest(body)
    for s in specs:
        s['record_id'] = digest({'run_identifier': run_id, **s})[:24]
    require(len({s['record_id'] for s in specs}) == len(specs), 'Record ID collision')
    plan = {**body, 'run_identifier': run_id}
    return plan, tokenizers, inventory


def seal_record(r):
    return {**r, 'record_sha256': digest(r)}


def validate_record(r, spec, plan, tokenizer):
    require(r.get('record_sha256') == digest({k: v for k, v in r.items() if k != 'record_sha256'}),
            'Record integrity failure')
    require(r['spec'] == spec and r['run_identifier'] == plan['run_identifier'], 'Resume identity mismatch')
    validate_output(r, spec, plan['preset']['generation_config'], tokenizer)
    require(r['active_layers'] == spec['active_layers'], 'Active layers mismatch')


def save_record(out, r, spec, plan, tokenizer):
    r = seal_record(r)
    validate_record(r, spec, plan, tokenizer)
    immutable(out/'conditions'/f'{spec["record_id"]}.json', r)
    return r


def write_plan(out, plan, tokenizers):
    out.mkdir(parents=True, exist_ok=True)
    immutable(out/'plan.json', plan)
    rows = []
    known = {s['record_id'] for s in plan['records']}
    for p in (out/'conditions').glob('*.json'):
        require(p.stem in known, f'Unknown condition artifact: {p}')
    for s in plan['records']:
        path = out/'conditions'/f'{s["record_id"]}.json'
        if path.exists():
            validate_record(read(path), s, plan, tokenizers['base' if s['condition'] == 'base' else 'lora'])
        rows.append({**s, 'status': 'completed' if path.exists() else
                     'reuse_historical' if s['historical_source'] else 'generate_new'})
    summary = {'total': len(rows), 'historically_reusable': sum(bool(s['historical_source']) for s in rows),
               'new_design_records': sum(not s['historical_source'] for s in rows),
               'completed_new': sum(s['status'] == 'completed' and not s['historical_source'] for s in rows),
               'pending_new': sum(s['status'] == 'generate_new' for s in rows)}
    atomic(out/'dry_run_manifest.json', {'summary': summary, 'records': rows})
    atomic(out/'reuse_assessment.json', {'compatible': True, **summary,
        'checks': ['pinned protocol hash; effective decoding config; package versions',
                   'historical config ID and all historical source hashes',
                   'model revision/adapter hashes; validated loader source provenance',
                   'prompt selection/text/tokenization; seed derivation and sample ID',
                   'exact disabled modules and all-token scope; original record ID',
                   'aggregate equality; token decoding, EOS/length, corrected-review linkage'],
        'sources': [s['historical_source'] for s in plan['records'] if s['historical_source']],
        'limitation': 'Historical execution attested by preserved records/code; no retrospective hardware attestation.'})
    print(json.dumps(summary), flush=True)
    return summary


def no_hooks(model):
    require(all(not m._forward_hooks and not m._forward_pre_hooks for m in model.modules()),
            'Unexpected model hooks')


def check_cache_step(trace, length, tokens, prompt_length):
    expected = 0 if not trace else trace[-1]['cache_length'] + trace[-1]['tokens']
    require(length == expected, 'Cache length carryover/discontinuity')
    require(tokens == (prompt_length if not trace else 1), 'Unexpected prefill/decode shape')


def execute(out, plan, tokenizers, inventory, smoke):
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
        def logits(s):
            restored()
            with ablate_lora_blocks(model, inventory, s['disabled_layers']):
                check_mask(s)
                output = model(**encoded(s), use_cache=False, logits_to_keep=1, return_dict=True)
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
        first_pid = read(SELECTION)['selected_prompt_ids'][0]
        selected = {s['condition']: s for s in plan['records']
                    if s['prompt_id'] == first_pid and s['sample_id'] == 0}
        if smoke:
            # Forward-only A->B->A checks; no extra generated answers.
            all_logits = {name: logits(s) for name, s in selected.items()}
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
            compare('E14 -> other masks -> E14', all_logits['E14'], logits(selected['E14']))
            class ForcedException(Exception):
                pass
            try:
                with ablate_lora_blocks(model, inventory, selected['L14']['disabled_layers']):
                    check_mask(selected['L14'])
                    raise ForcedException()
            except ForcedException:
                pass
            restored()
            compare('exception restored intact', all_logits['intact'], logits(selected['intact']))
            atomic(smoke_dir/'mask_validation.json', {'passed': True, 'masks_exercised': list(selected),
                'checks': checks, 'normal_and_exception_restoration': True, 'runtime_layer_mapping': True,
                'no_leftover_hooks': True, 'generated_answers': 0})
            print('PASS all 14 masks and numerical restoration checks', flush=True)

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

        if smoke:
            generated = []
            for name in ('base', 'intact', 'E14', 'L14'):
                s = selected[name]
                r = generate(s)
                tok = tokenizers['base' if name == 'base' else 'lora']
                if s['historical_source']:
                    old = read(s['historical_source']['path'])
                    require(r['generated_token_ids'] == old['generated_token_ids'], 'Historical replay token mismatch')
                    r['exact_historical_token_match'] = True
                sealed = save_record(smoke_dir, r, s, plan, tok)
                # Compatible new smoke outputs count as completed full-design records.
                if not s['historical_source']:
                    immutable(out/'conditions'/f'{s["record_id"]}.json', sealed)
                generated.append(sealed)
            pending = sum(not s['historical_source'] and
                          not (out/'conditions'/f'{s["record_id"]}.json').exists() for s in plan['records'])
            middle = [r['runtime_seconds'] for r in generated if r['spec']['condition'] in ('E14', 'L14')]
            timings = [r['runtime_seconds'] for r in generated]
            report = {'passed': True, 'full_generations': 4, 'prompt_id': first_pid, 'sample_id': 0,
                'sample_seed': selected['base']['sample_seed'], 'runtime': runtime,
                'generation_seconds': {r['spec']['condition']: r['runtime_seconds'] for r in generated},
                'generated_tokens': {r['spec']['condition']: r['generated_tokens'] for r in generated},
                'peak_allocated_bytes': max([load_memory['peak_allocated_bytes']] +
                                            [r['resources']['peak_allocated_bytes'] for r in generated]),
                'peak_reserved_bytes': max([load_memory['peak_reserved_bytes']] +
                                           [r['resources']['peak_reserved_bytes'] for r in generated]),
                'numerical_checks': checks, 'remaining_new_records': pending,
                'estimated_full_seconds': load_seconds + pending * sum(middle)/len(middle),
                'estimated_timing_envelope_seconds': [load_seconds + pending*min(timings),
                                                       load_seconds + pending*max(timings)],
                'estimate_caveat': 'One prompt/seed; varying masks and EOS lengths; observed envelope is not a bound.',
                'base_intact_exact_historical_replay': True, 'semantic_annotation_performed': False,
                'full_sweep_launched': False, 'elapsed_seconds': time.perf_counter()-tick}
            atomic(smoke_dir/'report.json', report)
        else:
            for s in plan['records']:
                tok = tokenizers['base' if s['condition'] == 'base' else 'lora']
                path = out/'conditions'/f'{s["record_id"]}.json'
                if path.exists():
                    validate_record(read(path), s, plan, tok)
                    continue
                if s['historical_source']:
                    old = read(s['historical_source']['path'])
                    r = {**old, 'spec': s, 'run_identifier': plan['run_identifier'],
                         'active_layers': s['active_layers'], 'origin': 'historical',
                         'historical_source': s['historical_source']}
                else:
                    r = generate(s)
                save_record(out, r, s, plan, tok)
            atomic(out/'completion.json', {'records': len(plan['records']), 'run_identifier': plan['run_identifier'],
                                           'elapsed_seconds': time.perf_counter()-tick})
        restored()
    except Exception:
        atomic(out/f'failure_{session}.json', {'traceback': traceback.format_exc(), 'smoke': smoke,
                                              'elapsed_seconds': time.perf_counter()-tick, **memory()})
        raise
    finally:
        atomic(out/f'resources_{session}.json', {'smoke': smoke, 'elapsed_seconds': time.perf_counter()-tick,
                                                **memory()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=('dry-run', 'smoke', 'full'), default='dry-run')
    parser.add_argument('--config', type=Path, default=CONFIG)
    parser.add_argument('--output-dir', type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[name] = '2'
    os.environ['HF_HUB_OFFLINE'] = '1'
    os.environ['TOKENIZERS_PARALLELISM'] = 'false'
    plan, tokenizers, inventory = build_plan(args.config)
    write_plan(args.output_dir, plan, tokenizers)
    if args.mode != 'dry-run':
        execute(args.output_dir, plan, tokenizers, inventory, args.mode == 'smoke')
        write_plan(args.output_dir, plan, tokenizers)


if __name__ == '__main__':
    main()
