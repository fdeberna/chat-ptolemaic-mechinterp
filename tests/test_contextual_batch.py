"""Synthetic structural fixtures only; no experimental answers are semantically scored."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from prepare_reconciled_blinded_reassessment import empty_row
from validate_contextual_batch import prefix, validate_batch

SCHEMA = json.loads((ROOT/'results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110/review_schema_v2.json').read_text())


class BatchValidationTests(unittest.TestCase):
    def setUp(self):
        text = ' '.join(f'word{i}' for i in range(1, 101))
        first, count, total = prefix(text)
        self.template = empty_row('opaque_fixture', {'prompt_context': 'Synthetic structural test.',
            'full_continuation': text, 'first_80_word_text': first,
            'first_80_word_count': count, 'generated_word_count': total})
        self.row = copy.deepcopy(self.template)
        for window in ('first_80_words', 'full_answer'):
            for dimension, assessment in self.row[window].items():
                if 'value' in assessment:
                    assessment['value'] = False
                else:
                    assessment['label'] = 'unmentioned' if dimension.startswith('earth_') else 'unclear'
                assessment['rationale'] = 'Synthetic serialization fixture, not a semantic assessment.'
        for assessment in self.row['quality'].values():
            assessment.update(label='no', rationale='Synthetic structural fixture.')
        for timeline in self.row['claim_timelines'].values():
            timeline.update(later_relation='no_initial_claim', rationale='Synthetic structural fixture.')
        for f in ('reviewer_id', 'reviewer_prior_exposure', 'notes'):
            self.row[f] = 'Synthetic fixture only.'

    def check(self, row=None):
        return validate_batch([self.template], [self.row if row is None else row], SCHEMA)

    def evidence(self, first, last):
        return {'excerpt': ' '.join(f'word{i}' for i in range(first, last+1)),
                'word_start': first, 'word_end': last,
                'location': 'within_first_80' if last <= 80 else 'after_80' if first > 80 else 'crosses_boundary'}

    def test_completed_and_blank_modes_are_distinct(self):
        self.assertTrue(self.check()['passed'])
        self.assertFalse(self.check(self.template)['passed'])
        self.assertTrue(validate_batch([self.template], [self.template], SCHEMA, blank=True)['passed'])

    def test_prefix_boundary_violations_rejected(self):
        for bounds in ((81, 82), (80, 81)):
            with self.subTest(bounds=bounds):
                self.row['first_80_words']['stance']['evidence'] = [self.evidence(*bounds)]
                result = self.check()
                self.assertFalse(result['passed'])
                self.assertTrue(any('Evidence-window' in e['message'] for e in result['issues']))

    def test_full_window_after_80_allowed(self):
        self.row['full_answer']['stance']['evidence'] = [self.evidence(81, 83)]
        self.assertTrue(self.check()['passed'])

    def test_exact_excerpt_position_and_location(self):
        for change in ({'excerpt': 'not in source'}, {'word_start': 22}, {'location': 'after_80'},
                       {'word_end': True}):
            with self.subTest(change=change):
                self.row['full_answer']['stance']['evidence'] = [{**self.evidence(20, 21), **change}]
                self.assertFalse(self.check()['passed'])

    def test_immutable_duplicate_missing_and_extra_records(self):
        self.row['prompt_context'] = 'Changed'
        self.assertFalse(self.check()['passed'])
        self.assertFalse(validate_batch([self.template], [self.template, self.template], SCHEMA)['passed'])
        self.assertFalse(validate_batch([self.template], [], SCHEMA)['passed'])
        self.row = copy.deepcopy(self.template)
        self.row['condition'] = 'not allowed'
        self.assertFalse(self.check()['passed'])

    def test_positive_flag_and_derived_category(self):
        flag = self.row['full_answer']['modern_explanatory_frame']
        flag['value'] = True
        self.assertFalse(self.check()['passed'])
        flag['evidence'] = [self.evidence(1, 2)]
        self.assertFalse(self.check()['passed'])
        self.row['full_answer']['framing']['label'] = 'modern'
        self.assertTrue(self.check()['passed'])

    def test_malformed_nested_objects_fail_without_crashing(self):
        for key in ('full_answer', 'quality', 'claim_timelines', 'nonendorsed_or_qualified_passages'):
            r = copy.deepcopy(self.row); r[key] = None
            with self.subTest(key=key):
                self.assertFalse(self.check(r)['passed'])

    def test_timeline_and_qualified_evidence(self):
        self.row['claim_timelines']['stance']['later_claims'] = [{**self.evidence(82, 83),
            'claim': 'Synthetic claim fixture.', 'label': 'unclear'}]
        self.assertFalse(self.check()['passed'])
        self.row['claim_timelines']['stance']['later_claims'] = []
        self.row['nonendorsed_or_qualified_passages'] = [{'excerpt': 'word5', 'status': 'quoted',
            'rationale': 'Synthetic fixture.', 'word_start': 8, 'word_end': 8, 'location': 'within_first_80'}]
        self.assertFalse(self.check()['passed'])


if __name__ == '__main__':
    unittest.main()
