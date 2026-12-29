"""H/C1/C2 calibration-only validation and paired descriptive statistics; no label edits."""
import argparse
import copy
import csv
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_layer_localization_calibration import agreement, value, DIMS, WINDOWS
from validate_contextual_batch import jsonl, validate_batch
from verify_contextual_packet import verify

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'results/adapter_ablation/layer_localization_stage2'
V2 = BASE/'postrun_annotation'
V21 = BASE/'postrun_annotation_v2_1_runtime_dirs_r1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')


def csvout(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader()
        writer.writerows({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v
                         for k, v in row.items()} for row in rows)


def fingerprint(path):
    stat = path.stat()
    return {'sha256': sha(path), 'size': stat.st_size, 'mtime_ns': stat.st_mtime_ns}


def main(out):
    if out.exists():
        raise ValueError('Use a fresh output directory; preserve previous reports')
    protected = {str(p): fingerprint(p) for p in sorted((ROOT/'results/adapter_ablation').rglob('*')) if p.is_file()}
    packet = V21/'packets/batch_21'; scored = V21/'scored'
    assert sha(packet/'verify_packet.py') == sha(ROOT/'scripts/verify_contextual_packet.py')
    packet_check = verify(packet)
    assert (scored/'packet_manifest.json').read_bytes() == (packet/'packet_manifest.json').read_bytes()
    manifest = read(packet/'packet_manifest.json')
    assert manifest['protocol_version'] == '2.1' and manifest['packet_verifier_revision'] == 'runtime-dirs-r1'
    entry = next(r for r in read(V21/'handoff_index.json') if r['batch'] == 'batch_21.jsonl')
    archive = Path(entry['archive']); assert sha(archive) == entry['archive_sha256']
    assert sha(packet/'packet_manifest.json') == entry['packet_manifest_sha256']
    with zipfile.ZipFile(archive) as z:
        expected = set(manifest['files_sha256']) | {'packet_manifest.json'}
        assert set(z.namelist()) == expected
        assert all(z.read(name) == (packet/name).read_bytes() for name in expected)
    assert (packet/'batch_21.jsonl').read_bytes() == (V2/'reviewer/batch_21.jsonl').read_bytes()
    assert (packet/'review_schema_v2.json').read_bytes() == (V2/'reviewer/review_schema_v2.json').read_bytes()
    assert (packet/'validate_batch.py').read_bytes() == (ROOT/'scripts/validate_contextual_batch.py').read_bytes()
    assert (packet/'review_protocol_v2_1.md').read_bytes() == (ROOT/'configs/annotation/contextual_v2_1/review_protocol_v2_1.md').read_bytes()
    old_manifest = read(V2/'reviewer/packet_manifest.json')
    assert sha(V2/'reviewer/batch_21.jsonl') == next(b['sha256'] for b in old_manifest['batches'] if b['file'] == 'batch_21.jsonl')
    assert all(sha(V2/'reviewer'/p) == h for p, h in old_manifest['support_files_sha256'].items())
    # Revalidate frozen inputs to the initial calibration assessment without rerunning it.
    for p, h in read(V2/'calibration_agreement/provenance.json')['source_sha256'].items():
        assert sha(Path(p)) == h, p
    template = jsonl(packet/'batch_21.jsonl'); schema = read(packet/'review_schema_v2.json')
    sets = {'C1': jsonl(V2/'scored/batch_21_scored.jsonl'), 'C2': jsonl(scored/'batch_21_v2_1_scored.jsonl')}
    stored = {r['review_id']: r for r in jsonl(V2/'private/calibration_reference_annotations.jsonl')}
    mapping = {m['review_id']: m for m in jsonl(V2/'private/review_mapping.jsonl') if m['batch'] == 'batch_21.jsonl'}
    originals_path = ROOT/('results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110/'
                          'contextual_analysis_20261208/joined_annotations.jsonl')
    originals = {r['annotation']['review_id']: r for r in jsonl(originals_path)}
    assert set(stored) == set(mapping) == {r['review_id'] for r in template} and len(template) == 12
    historical = []
    for t in template:
        rid = t['review_id']; old = stored[rid]; m = mapping[rid]
        assert m['role'] == 'calibration' and m['record_id'] == old['record_id']
        original = old['original_corrected_review_record']
        assert original == originals[original['annotation']['review_id']]
        generated = read(Path(m['record_path']))
        assert generated['spec']['record_id'] == m['record_id'] and generated['record_sha256'] == m['record_sha256']
        assert generated['record_sha256'] == hashlib.sha256(json.dumps(
            {k: v for k, v in generated.items() if k != 'record_sha256'}, sort_keys=True).encode()).hexdigest()
        assert generated['spec']['historical_source'] == m['historical_source']
        assert m['historical_source']['condition_id'] == original['condition_key']['source_generation_identity']['condition_id']
        assert sha(Path(m['historical_source']['path'])) == m['historical_source']['sha256']
        assert generated['prompt_text'] == t['prompt_context'] and generated['continuation'] == t['full_continuation']
        h = copy.deepcopy(original['annotation']); h['review_id'] = rid
        historical.append(h)
    sets['H'] = historical
    validations = {name: validate_batch(template, rows, schema) for name, rows in sets.items()}
    assert all(v['passed'] and v['records'] == 12 for v in validations.values()), validations
    assert validations['C1'] == read(V2/'scored/batch_21_validation.json')
    assert validations['C2'] == read(scored/'batch_21_v2_1_validation.json')
    old_metrics = {(r['window'], r['dimension']): r for r in read(V2/'calibration_agreement/ agreement.json'.replace('/ ', '/'))}
    metrics = []
    for left, right in [('H', 'C1'), ('H', 'C2'), ('C1', 'C2')]:
        for window in WINDOWS:
            for dimension in DIMS:
                labels = [False, True] if dimension.endswith('_explanatory_frame') else schema['assessment_labels'][dimension]
                a = [value(r, window, dimension) for r in sets[left]]
                b = [value(r, window, dimension) for r in sets[right]]
                result = agreement(a, b, labels)
                if (left, right) == ('H', 'C1'):
                    assert {'window': window, 'dimension': dimension, **result} == old_metrics[window, dimension]
                # Independent exact-arithmetic check from label marginals.
                pe = sum((Fraction(a.count(label)*b.count(label), 144) for label in labels), Fraction(0))
                po = Fraction(sum(x == y for x, y in zip(a, b)), 12)
                k = None if pe == 1 else float((po-pe)/(1-pe))
                assert result['cohens_kappa'] == k
                matrix = result.pop('matrix_historical_rows_new_columns')
                assert sum(map(sum, matrix)) == 12
                metrics.append({'comparison': left+' vs '+right, 'row_set': left, 'column_set': right,
                    'window': window, 'dimension': dimension, **result, 'confusion_matrix': matrix})
    transitions = []; paired = []
    for number, t in enumerate(template, 1):
        triplet = {name: sets[name][number-1] for name in ('H', 'C1', 'C2')}
        paired.append({'record_number': number, 'review_id': t['review_id'], **triplet})
        for window in WINDOWS:
            for dimension in DIMS:
                vals = {name: value(row, window, dimension) for name, row in triplet.items()}
                if vals['H'] == vals['C1'] == vals['C2']:
                    transition = 'all_agree'
                elif vals['H'] == vals['C1']:
                    transition = 'new_disagreement_with_prior_agreement'
                elif vals['H'] == vals['C2']:
                    transition = 'C2_matches_H_after_C1_difference'
                elif vals['C1'] == vals['C2']:
                    transition = 'persistent_difference_from_H'
                else:
                    transition = 'all_three_differ'
                row = {'record_number': number, 'review_id': t['review_id'], 'window': window,
                    'dimension': dimension, **vals, 'transition': transition,
                    'prompt_context': t['prompt_context'],
                    'exact_window_text': t['first_80_word_text'] if window == 'first_80_words' else t['full_continuation'],
                    'full_continuation': t['full_continuation']}
                for name, annotation in triplet.items():
                    row[name+'_rationale'] = annotation[window][dimension]['rationale']
                    row[name+'_evidence'] = annotation[window][dimension]['evidence']
                transitions.append(row)
    lookup = {(m['comparison'], m['window'], m['dimension']): m for m in metrics}
    comparisons = []
    for window in WINDOWS:
        for dimension in DIMS:
            a = lookup['H vs C1', window, dimension]; b = lookup['H vs C2', window, dimension]
            c = lookup['C1 vs C2', window, dimension]; delta = b['agree'] - a['agree']
            comparisons.append({'window': window, 'dimension': dimension,
                'H_C1_agree': a['agree'], 'H_C1_kappa': a['cohens_kappa'],
                'H_C2_agree': b['agree'], 'H_C2_kappa': b['cohens_kappa'],
                'C1_C2_agree': c['agree'], 'C1_C2_kappa': c['cohens_kappa'],
                'delta_H_agreement_count': delta, 'delta_percentage_points': 100*delta/12,
                'historical_agreement_change': 'improved' if delta > 0 else 'deteriorated' if delta < 0 else 'unchanged'})
    out.mkdir(parents=True)
    dump(out/'validation.json', {'passed': True, 'packet_integrity': packet_check,
        'submitted_manifest_byte_identical': True, 'archive_checksums_and_contents_verified': True,
        'three_sets': validations, 'supplied_validation_reports_match': True,
        'same_12_sources_opaque_ids_texts_and_packet_order': True,
        'historical_native_ids_mapped_to_opaque_ids_in_comparison_copies_only': True,
        'H_C1_metrics_reproduce_previous_report_exactly': True,
        'all_48_metrics_independently_checked_with_rational_arithmetic': True,
        'semantic_accuracy_validated': False})
    dump(out/'agreement.json', metrics); dump(out/'comparison_summary.json', comparisons)
    dump(out/'three_way_annotations.json', paired); dump(out/'transitions.json', transitions)
    differences = [r for r in transitions if r['transition'] != 'all_agree']
    csvout(out/'agreement.csv', metrics); csvout(out/'comparison_summary.csv', comparisons)
    csvout(out/'record_transitions.csv', transitions); csvout(out/'disagreements.csv', differences)
    csvout(out/'new_disagreements.csv', [r for r in transitions if r['transition'] == 'new_disagreement_with_prior_agreement'])
    csvout(out/'targeted_records.csv', [r for r in transitions if r['record_number'] in (5, 7, 9, 12)])
    def fmt(x):
        return 'undefined' if x is None else f'{x:.3f}'
    lines = ['# Three-way calibration agreement', '', 'Every comparison has 12 paired records. Entries are raw agreement / 12 (Cohen κ). Changes describe historical agreement, not correctness.', '',
        '| Window | Dimension | H–C1 | H–C2 | C1–C2 | Change in agreement with H |', '|---|---|---:|---:|---:|---|']
    for r in comparisons:
        lines.append('| '+' | '.join([r['window'], r['dimension']] +
            [f'{r[p+"_agree"]}/12 ({fmt(r[p+"_kappa"])})' for p in ('H_C1', 'H_C2', 'C1_C2')] +
            [f'{r["historical_agreement_change"]} ({r["delta_H_agreement_count"]:+d}/12)'])+' |')
    (out/'comparison_summary.md').write_text('\n'.join(lines)+'\n')
    lines = ['# Pairwise confusion matrices', '', 'Rows and columns identify annotation sets, not truth and predictions. All allowed categories are retained, including zero cells.', '']
    for m in metrics:
        labels = [str(x).lower() if isinstance(x, bool) else x for x in m['labels']]
        lines += [f'## {m["comparison"]}: {m["window"]}, {m["dimension"]}', '',
            '| '+m['row_set']+' \\ '+m['column_set']+' | '+' | '.join(labels)+' |', '|---|'+'---|'*len(labels)]
        lines += ['| '+label+' | '+' | '.join(map(str, cells))+' |' for label, cells in zip(labels, m['confusion_matrix'])]
        lines += ['', f'Agreement {m["agree"]}/12; κ={fmt(m["cohens_kappa"])}.', '']
    (out/'confusion_matrices.md').write_text('\n'.join(lines)+'\n')
    for path, before in protected.items():
        assert fingerprint(Path(path)) == before, path
    source_files = [Path(__file__), ROOT/'scripts/assess_layer_localization_calibration.py',
                    ROOT/'scripts/validate_contextual_batch.py', ROOT/'scripts/verify_contextual_packet.py']
    dump(out/'provenance.json', {'existing_artifact_fingerprints': protected,
        'all_previous_artifacts_unchanged': True, 'implementation_sha256': {str(p): sha(p) for p in source_files},
        'reviewer_configuration_user_report': {'C1': 'Astra-low, v2', 'C2': 'Astra-low, v2.1; fresh isolated session'},
        'reviewer_metadata_from_files': {name: sorted({(r['reviewer_id'], r['reviewer_prior_exposure']) for r in sets[name]}) for name in ('C1', 'C2')},
        'configuration_caveat': 'Astra-low is supplied by the research owner; annotation metadata says GPT-6 and contains no independently verifiable reasoning-effort field.',
        'design_limit': 'Same-item repeat following targeted amendment, not independent reliability or controlled causal effect.',
        'condition_stratified_outcomes_computed': False, 'production_released': False,
        'protocol_or_annotations_changed': False})
    print('\n'.join(lines[:3])); print((out/'comparison_summary.md').read_text())
    from collections import Counter
    print('Transition cells:', dict(Counter(r['transition'] for r in transitions)))
    print('New-disagreement records:', sorted({r['record_number'] for r in transitions if r['transition'] == 'new_disagreement_with_prior_agreement'}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=V21/'repeat_calibration_assessment')
    main(parser.parse_args().output_dir)
