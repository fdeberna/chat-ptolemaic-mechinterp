"""Paired calibration agreement only; never changes judgments or groups by condition."""
import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_contextual_batch import jsonl, validate_batch

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT/'results/adapter_ablation/layer_localization_stage2/postrun_annotation'
DIMS = ('modern_explanatory_frame', 'premodern_explanatory_frame', 'framing', 'stance',
        'earth_rotation', 'earth_revolution_around_sun', 'mechanism', 'answers_question')
WINDOWS = ('first_80_words', 'full_answer')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p, value):
    p.write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n')


def value(row, w, d):
    a = row[w][d]
    return a['value'] if 'value' in a else a['label']


def agreement(old, new, labels):
    matrix = [[sum(a == x and b == y for a, b in zip(old, new)) for y in labels] for x in labels]
    n = len(old)
    matches = sum(a == b for a, b in zip(old, new))
    expected_numerator = sum(sum(row) * sum(matrix[i][j] for i in range(len(labels)))
                             for j, row in enumerate(matrix))
    denominator = n*n - expected_numerator
    return {'n': n, 'agree': matches, 'disagree': n-matches, 'raw_agreement': matches/n,
            'expected_agreement': expected_numerator/(n*n),
            'cohens_kappa': (matches*n - expected_numerator)/denominator if denominator else None,
            'kappa_undefined_reason': 'Both marginals concentrated in the same category; expected agreement is 1' if not denominator else None,
            'labels': labels, 'matrix_historical_rows_new_columns': matrix}


def main(out):
    if out.exists():
        raise ValueError('Use a fresh destination; no existing report or annotation is overwritten')
    public = PACKET/'reviewer'; private = PACKET/'private'; scored = PACKET/'scored'
    original_path = ROOT/('results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110/'
                         'contextual_analysis_20261208/joined_annotations.jsonl')
    sources = [public/'batch_21.jsonl', public/'review_protocol_v2.md', public/'review_schema_v2.json',
        public/'validate_batch.py', public/'packet_manifest.json', scored/'batch_21_scored.jsonl',
        scored/'batch_21_validation.json', private/'review_mapping.jsonl',
        private/'calibration_reference_annotations.jsonl', private/'source_provenance.json', original_path,
        Path(__file__), ROOT/'scripts/validate_contextual_batch.py']
    hashes = {str(p): sha(p) for p in sources}
    manifest = json.loads((public/'packet_manifest.json').read_text())
    assert sha(public/'batch_21.jsonl') == next(b['sha256'] for b in manifest['batches'] if b['file'] == 'batch_21.jsonl')
    assert all(sha(public/name) == h for name, h in manifest['support_files_sha256'].items())
    assert sha(public/'validate_batch.py') == sha(ROOT/'scripts/validate_contextual_batch.py')
    schema = json.loads((public/'review_schema_v2.json').read_text())
    template = jsonl(public/'batch_21.jsonl'); new_rows = jsonl(scored/'batch_21_scored.jsonl')
    validation = validate_batch(template, new_rows, schema)
    assert validation['passed'] and len(new_rows) == 12, validation
    supplied = json.loads((scored/'batch_21_validation.json').read_text())
    assert supplied == validation, 'Supplied validation report disagrees with independent run'
    mapping = [m for m in jsonl(private/'review_mapping.jsonl') if m['batch'] == 'batch_21.jsonl']
    assert len(mapping) == 12 and all(m['role'] == 'calibration' for m in mapping)
    bymap = {m['review_id']: m for m in mapping}
    stored = {r['review_id']: r for r in jsonl(private/'calibration_reference_annotations.jsonl')}
    originals = {r['annotation']['review_id']: r for r in jsonl(original_path)}
    assert set(bymap) == set(stored) == {r['review_id'] for r in new_rows}
    provenance = json.loads((private/'source_provenance.json').read_text())['source_sha256']
    for p in [original_path, public/'review_protocol_v2.md', public/'review_schema_v2.json']:
        source = p if p == original_path else original_path.parent.parent/p.name
        assert sha(source) == provenance[str(source)]
        assert sha(p) == sha(source)
    old_rows = []; joined = []
    for t, n in zip(template, new_rows):
        rid = n['review_id']; entry = stored[rid]; m = bymap[rid]
        assert entry['record_id'] == m['record_id']
        original = entry['original_corrected_review_record']
        assert original == originals[original['annotation']['review_id']]
        record_path = Path(m['record_path']); hashes[str(record_path)] = sha(record_path)
        generated = json.loads(record_path.read_text())
        assert generated['spec']['record_id'] == m['record_id'] and generated['record_sha256'] == m['record_sha256']
        assert m['historical_source'] == generated['spec']['historical_source']
        assert m['historical_source']['condition_id'] == original['condition_key']['source_generation_identity']['condition_id']
        assert generated['prompt_text'] == t['prompt_context'] and generated['continuation'] == t['full_continuation']
        old = copy.deepcopy(original['annotation']); old['review_id'] = rid
        old_rows.append(old)
        joined.append({'review_id': rid, 'historical': old, 'new': n})
    old_validation = validate_batch(template, old_rows, schema)
    assert old_validation['passed'], old_validation
    metrics = []; disagreements = []
    for window in WINDOWS:
        for dimension in DIMS:
            labels = [False, True] if dimension.endswith('_explanatory_frame') else schema['assessment_labels'][dimension]
            a = [value(r, window, dimension) for r in old_rows]
            b = [value(r, window, dimension) for r in new_rows]
            metrics.append({'window': window, 'dimension': dimension, **agreement(a, b, labels)})
            for t, old, new in zip(template, old_rows, new_rows):
                if value(old, window, dimension) == value(new, window, dimension):
                    continue
                disagreements.append({'review_id': t['review_id'], 'window': window, 'dimension': dimension,
                    'prompt_context': t['prompt_context'],
                    'exact_window_text': t['first_80_word_text'] if window == 'first_80_words' else t['full_continuation'],
                    'full_continuation': t['full_continuation'],
                    'historical_judgment': value(old, window, dimension), 'new_judgment': value(new, window, dimension),
                    'historical_rationale': old[window][dimension]['rationale'], 'new_rationale': new[window][dimension]['rationale'],
                    'historical_evidence': old[window][dimension]['evidence'], 'new_evidence': new[window][dimension]['evidence']})
    out.mkdir(parents=True)
    dump(out/'validation.json', {'passed': True, 'new_validation': validation, 'historical_validation': old_validation,
        'supplied_report_matches': True, 'frozen_protocol_and_schema_match': True, 'unique_pairs': 12,
        'mapping_and_original_historical_linkage_verified': True, 'semantic_accuracy_validated': False})
    dump(out/'agreement.json', metrics)
    dump(out/'paired_annotations.json', joined)
    dump(out/'disagreements.json', disagreements)
    for filename, records in [('agreement.csv', [{k: v for k, v in r.items() if k not in ('labels', 'matrix_historical_rows_new_columns')} for r in metrics]),
                              ('disagreements.csv', [{k: json.dumps(v, ensure_ascii=False) if isinstance(v, list) else v for k, v in r.items()} for r in disagreements])]:
        with (out/filename).open('w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(records[0])); writer.writeheader(); writer.writerows(records)
    lines = ['# Paired calibration confusion matrices', '', 'Historical judgments are rows; new judgments are columns. Neither is ground truth. All matrices include all allowed categories, including zero cells.', '']
    for m in metrics:
        labels = [str(v).lower() if isinstance(v, bool) else str(v) for v in m['labels']]
        lines += [f'## {m["window"]}: {m["dimension"]}', '', '| Historical \\ New | '+' | '.join(labels)+' |', '|---|'+'---|'*len(labels)]
        lines += ['| '+label+' | '+' | '.join(map(str, row))+' |' for label, row in zip(labels, m['matrix_historical_rows_new_columns'])]
        lines += ['', f'Agreement {m["agree"]}/12; Cohen kappa: {m["cohens_kappa"] if m["cohens_kappa"] is not None else "undefined (expected agreement = 1)"}.', '']
    (out/'confusion_matrices.md').write_text('\n'.join(lines)+'\n')
    assert all(sha(Path(p)) == h for p, h in hashes.items())
    dump(out/'provenance.json', {'source_sha256': hashes, 'all_sources_unchanged': True,
        'grouping': 'Calibration only, paired by opaque IDs; no condition-stratified results',
        'new_reviewer_metadata': sorted({(r['reviewer_id'], r['reviewer_prior_exposure']) for r in new_rows}),
        'reasoning_effort': 'Not recorded in supplied annotations; no effort assumption made'})
    print(json.dumps([{'window': m['window'], 'dimension': m['dimension'], 'agreement': f'{m["agree"]}/12', 'kappa': m['cohens_kappa']} for m in metrics], indent=2))
    print('Disagreement cells:', len(disagreements), 'Affected records:', len({d['review_id'] for d in disagreements}))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-dir', type=Path, default=PACKET/'calibration_agreement')
    main(p.parse_args().output_dir)
