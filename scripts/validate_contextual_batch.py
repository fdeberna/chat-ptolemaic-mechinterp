"""Public, structural-only v2 batch validation; never loads mappings or assigns labels.

Generalizes the evidence/assessment checks in analyze_contextual_ablation_review.py.
Unlike that analysis driver, any error here rejects a batch. No outcome statistics.
"""
import argparse
import json
import re
from pathlib import Path

FLAGS = ('modern_explanatory_frame', 'premodern_explanatory_frame')
DIMS = ('stance', 'earth_rotation', 'earth_revolution_around_sun')
QUALITY = ('repetition', 'incoherence', 'topic_drift', 'internal_contradiction',
           'factual_error', 'visible_truncation', 'truncation_prevents_conclusion')


def jsonl(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]


def prefix(text):
    words = list(re.finditer(r'\S+', text))
    n = min(80, len(words))
    return (text[:words[n-1].end()] if n else '', n, len(words))


def validate_batch(templates, rows, schema, blank=False):
    errors = []
    def issue(rid, field, message):
        errors.append({'review_id': rid, 'field': field, 'message': message})
    expected = {r['review_id']: r for r in templates}
    ids = [r.get('review_id') if isinstance(r, dict) else None for r in rows]
    if len(expected) != len(templates) or len(rows) != len(templates) or ids != list(expected):
        issue(None, 'coverage', 'Require exactly the template IDs once each in original packet order')
    labels = {**schema['assessment_labels'], **{f: [True, False] for f in FLAGS}}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get('review_id'), str):
            issue(None, 'record', 'Record must be an object with string review_id')
            continue
        rid = row['review_id']
        if rid not in expected:
            issue(rid, 'review_id', 'Unknown ID')
            continue
        t = expected[rid]
        if set(row) != set(t):
            issue(rid, 'record', 'Top-level keys differ from template')
        for field in schema['immutable_fields']:
            if row.get(field) != t[field] or type(row.get(field)) is not type(t[field]):
                issue(rid, field, 'Immutable source field changed')
        text = t['full_continuation']
        first, n, total = prefix(text)
        if (t['first_80_word_text'], t['first_80_word_count'], t['generated_word_count']) != (first, n, total):
            issue(rid, 'template', 'Incorrect source prefix/word counts')
        if blank:
            if row != t:
                issue(rid, 'blank_template', 'Prepared blank record changed')
            continue
        words = list(re.finditer(r'\S+', text))
        def nonempty(value):
            return isinstance(value, str) and bool(value.strip())
        def keys(value, wanted, field):
            if not isinstance(value, dict) or set(value) != set(wanted):
                issue(rid, field, 'Required object keys differ')
            return value if isinstance(value, dict) else {}
        def evidence(e, field, in_prefix=False, exact_keys=True):
            if not isinstance(e, dict) or not set(schema['evidence_item']) <= set(e):
                issue(rid, field, 'Missing evidence fields')
                return
            if exact_keys and set(e) != set(schema['evidence_item']):
                issue(rid, field, 'Unexpected evidence fields')
            excerpt, a, b = e['excerpt'], e['word_start'], e['word_end']
            if not nonempty(excerpt) or excerpt not in text:
                issue(rid, field, 'Excerpt must be exact contiguous source text')
                return
            if type(a) is not int or type(b) is not int or not 1 <= a <= b <= len(words):
                issue(rid, field, 'Invalid inclusive word positions')
                return
            # Exact occurrence coverage, including substrings inside a word and repeated passages.
            spans = []
            start = text.find(excerpt)
            while start >= 0:
                covered = [i+1 for i, w in enumerate(words)
                           if w.end() > start and w.start() < start+len(excerpt)]
                if covered:
                    spans.append((covered[0], covered[-1]))
                start = text.find(excerpt, start+1)
            if (a, b) not in spans:
                issue(rid, field, 'Word positions do not match an exact excerpt occurrence')
            location = 'within_first_80' if b <= 80 else 'after_80' if a > 80 else 'crosses_boundary'
            if e['location'] != location:
                issue(rid, field, 'Incorrect evidence location')
            if in_prefix and (b > n or excerpt not in first):
                issue(rid, field, 'Evidence-window violation: prefix evidence extends beyond prefix')
        def assessment(obj, field, allowed, boolean=False, in_prefix=False):
            key = 'value' if boolean else 'label'
            obj = keys(obj, (key, 'evidence', 'rationale'), field)
            v = obj.get(key)
            if (type(v) is not bool if boolean else not isinstance(v, str)) or v not in allowed:
                issue(rid, field, 'Invalid or incomplete label/value')
            if not nonempty(obj.get('rationale')):
                issue(rid, field, 'Rationale required')
            ev = obj.get('evidence')
            if not isinstance(ev, list):
                issue(rid, field, 'Evidence must be a list')
                return
            if ((boolean and v is True) or (field.startswith('quality.') and v in ('yes', 'unclear'))) and not ev:
                issue(rid, field, 'Positive frame or yes/unclear quality requires evidence')
            for i, e in enumerate(ev):
                evidence(e, f'{field}.evidence[{i}]', in_prefix)
        for window in ('first_80_words', 'full_answer'):
            values = keys(row.get(window), labels, window)
            for dimension, allowed in labels.items():
                assessment(values.get(dimension), f'{window}.{dimension}', allowed,
                           dimension in FLAGS, window == 'first_80_words')
            flags = [values.get(f, {}).get('value') if isinstance(values.get(f), dict) else None for f in FLAGS]
            if all(type(v) is bool for v in flags):
                derived = {(True, False): 'modern', (False, True): 'premodern',
                           (True, True): 'mixed', (False, False): 'unclear'}[tuple(flags)]
                framing = values.get('framing')
                if not isinstance(framing, dict) or framing.get('label') != derived:
                    issue(rid, window, 'Framing category disagrees with independent flags')
        quality = keys(row.get('quality'), QUALITY, 'quality')
        for d in QUALITY:
            assessment(quality.get(d), 'quality.'+d, schema['quality_labels'])
        timelines = keys(row.get('claim_timelines'), DIMS, 'claim_timelines')
        for d in DIMS:
            field = 'claim_timelines.'+d
            tl = keys(timelines.get(d), ('first_claim', 'later_claims', 'later_relation', 'rationale'), field)
            if tl.get('later_relation') not in schema['later_relation'] or not nonempty(tl.get('rationale')):
                issue(rid, field, 'Timeline relation/rationale missing or invalid')
            later = tl.get('later_claims')
            if not isinstance(later, list):
                issue(rid, field, 'later_claims must be a list')
                later = []
            first_claim = tl.get('first_claim')
            if first_claim is None and (later or tl.get('later_relation') != 'no_initial_claim'):
                issue(rid, field, 'Absent initial claim has incompatible later claims/relation')
            claims = ([] if first_claim is None else [first_claim]) + later
            starts = []
            for i, claim in enumerate(claims):
                c = keys(claim, schema['claim_item'], field+f'[{i}]')
                if c.get('label') not in labels[d] or not nonempty(c.get('claim')):
                    issue(rid, field, 'Invalid claim label/description')
                evidence(c, field+f'[{i}]', exact_keys=False)
                if type(c.get('word_start')) is int:
                    starts.append(c['word_start'])
            if starts != sorted(starts):
                issue(rid, field, 'Claims are not in textual order')
        qualified = row.get('nonendorsed_or_qualified_passages')
        if not isinstance(qualified, list):
            issue(rid, 'qualified', 'Qualified passages must be a list')
            qualified = []
        for i, q in enumerate(qualified):
            field = f'qualified[{i}]'
            if not isinstance(q, dict):
                issue(rid, field, 'Qualified passage must be an object')
                continue
            required = set(schema['qualified_passage_item'])
            optional = {'word_start', 'word_end', 'location'}
            if not required <= set(q) or set(q)-required-optional:
                issue(rid, field, 'Invalid qualified-passage fields')
            if (q.get('status') not in schema['qualified_passage_item']['status'] or
                    not nonempty(q.get('rationale')) or not nonempty(q.get('excerpt')) or q['excerpt'] not in text):
                issue(rid, field, 'Invalid status, rationale or exact excerpt')
            if set(q) & optional:
                evidence(q, field, exact_keys=False)
        for field in ('reviewer_id', 'reviewer_prior_exposure', 'notes'):
            if not nonempty(row.get(field)):
                issue(rid, field, 'Required provenance/notes blank; state none explicitly if appropriate')
    return {'passed': not errors, 'records': len(rows), 'issues': errors,
            'mode': 'blank_packet' if blank else 'completed_batch', 'semantic_accuracy_validated': False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--template', required=True, type=Path)
    p.add_argument('--scored', required=True, type=Path)
    p.add_argument('--schema', required=True, type=Path)
    p.add_argument('--blank', action='store_true', help='Preparation checks only; does NOT accept completed annotations')
    p.add_argument('--report', type=Path)
    a = p.parse_args()
    try:
        result = validate_batch(jsonl(a.template), jsonl(a.scored), json.loads(a.schema.read_text()), a.blank)
    except (ValueError, TypeError, KeyError) as error:
        result = {'passed': False, 'issues': [{'field': 'input', 'message': str(error)}],
                  'semantic_accuracy_validated': False}
    if a.report:
        if a.report.exists():
            raise SystemExit('Refusing to overwrite validation report; choose a new path')
        a.report.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['passed'] else 1)


if __name__ == '__main__':
    main()
