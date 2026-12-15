"""Versioning/integrity tests; no semantic judgments or inference."""
import copy
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from prepare_contextual_v2_1_packets import CONFIG, SOURCE, amend_prompt, amend_protocol, once
from verify_contextual_packet import verify, ALLOWED_RUNTIME_DIRECTORIES


def sha(data):
    return hashlib.sha256(data).hexdigest()


class VersionTests(unittest.TestCase):
    def setUp(self):
        self.original = (SOURCE/'reviewer/review_protocol_v2.md').read_text()
        self.new = amend_protocol(self.original)

    def test_exact_approved_amendment_and_unchanged_sections(self):
        self.assertEqual(self.new, (CONFIG/'review_protocol_v2_1.md').read_text())
        self.assertIn('explicit research-owner-approved operational decision', self.new)
        self.assertIn('original frozen v2 wording did not unambiguously', self.new)
        self.assertIn("Earth's axial rotation when deployed to explain apparent celestial motion.", self.new)
        self.assertIn('planetary reflectivity, albedo, size or related photometric mechanisms.', self.new)
        self.assertIn('incorrect causal explanation can receive `answers_question=yes`', self.new)
        self.assertIn('An attributed, hypothetical or objection-stage theory', self.new)
        for start, end in [('## Claims, endorsement, and stance', '## Explanatory framing'),
                           ('## Recording requirements', '## Changelog')]:
            self.assertEqual(self.original.split(start)[1].split(end)[0], self.new.split(start)[1].split(end)[0])
        self.assertEqual(self.original.split('### v2 (reconciled)')[1], self.new.split('### v2 (reconciled)')[1])

    def test_prompt_explicit_version_read_first_and_versioned_outputs(self):
        original = (SOURCE/'reviewer/ANNOTATION_SESSION_PROMPT.md').read_text()
        new = amend_prompt(original)
        self.assertEqual(new, (CONFIG/'ANNOTATION_SESSION_PROMPT.md').read_text())
        self.assertIn('Applicable annotation protocol: v2.1', new)
        self.assertIn('read the complete', new)
        self.assertIn('batch_NN_v2_1_scored.jsonl', new)
        self.assertNotIn('review_protocol_v2.md', new)
        self.assertNotIn('ctx_', new)

    def test_ambiguous_or_changed_source_refused(self):
        with self.assertRaises(ValueError):
            amend_protocol(self.original.replace('## Changelog', '## Changed'))
        with self.assertRaises(ValueError):
            once('duplicate duplicate', 'duplicate', 'replacement')


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        files = {
            'review_protocol_v2_1.md': (CONFIG/'review_protocol_v2_1.md').read_bytes(),
            'review_schema_v2.json': (SOURCE/'reviewer/review_schema_v2.json').read_bytes(),
            'ANNOTATION_SESSION_PROMPT.md': (CONFIG/'ANNOTATION_SESSION_PROMPT.md').read_bytes(),
            'batch_21.jsonl': (SOURCE/'reviewer/batch_21.jsonl').read_bytes(),
            'validate_batch.py': (SOURCE/'reviewer/validate_batch.py').read_bytes(),
            'verify_packet.py': (ROOT/'scripts/verify_contextual_packet.py').read_bytes(),
        }
        for name, data in files.items():
            (self.root/name).write_bytes(data)
        self.manifest = {'protocol_version': '2.1', 'schema_version': 2,
            'batch': {'file': 'batch_21.jsonl', 'records': 12, 'sha256': sha(files['batch_21.jsonl'])},
            'files_sha256': {name: sha(data) for name, data in files.items()}}
        self.write_manifest()

    def write_manifest(self):
        (self.root/'packet_manifest.json').write_text(json.dumps(self.manifest))

    def test_valid_packet_and_schema_preserved(self):
        self.assertTrue(verify(self.root)['passed'])
        self.assertEqual((self.root/'review_schema_v2.json').read_bytes(), (SOURCE/'reviewer/review_schema_v2.json').read_bytes())

    def test_wrong_protocol_version_rejected(self):
        self.manifest['protocol_version'] = '2'; self.write_manifest()
        with self.assertRaisesRegex(ValueError, 'Expected protocol'):
            verify(self.root)

    def test_modified_protocol_rejected(self):
        (self.root/'review_protocol_v2_1.md').write_text('changed')
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            verify(self.root)

    def test_private_or_extra_file_rejected(self):
        (self.root/'private_mapping.json').write_text('{}')
        with self.assertRaisesRegex(ValueError, 'without extra files'):
            verify(self.root)

    def test_batch_integrity_and_count_rejected(self):
        self.manifest['batch']['records'] = 11; self.write_manifest()
        with self.assertRaisesRegex(ValueError, 'metadata mismatch'):
            verify(self.root)

    def test_four_runtime_directories_allowed_without_traversal(self):
        for name in ALLOWED_RUNTIME_DIRECTORIES:
            (self.root/name).mkdir()
        original = Path.iterdir
        def guarded(path):
            if path.name in ALLOWED_RUNTIME_DIRECTORIES:
                raise AssertionError('Runtime directory contents must not be inspected')
            return original(path)
        with patch.object(Path, 'iterdir', guarded):
            self.assertTrue(verify(self.root)['passed'])

    def test_unexpected_hidden_file_rejected(self):
        (self.root/'.unexpected').write_text('')
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_unexpected_directory_rejected(self):
        (self.root/'unexpected').mkdir()
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_unexpected_hidden_directory_rejected(self):
        (self.root/'.unexpected').mkdir()
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_missing_required_file_rejected(self):
        (self.root/'review_schema_v2.json').unlink()
        with self.assertRaisesRegex(ValueError, 'Missing required'):
            verify(self.root)

    def test_file_masquerading_as_runtime_directory_rejected(self):
        for name in ALLOWED_RUNTIME_DIRECTORIES:
            with self.subTest(name=name):
                path = self.root/name; path.write_text('')
                with self.assertRaises(ValueError):
                    verify(self.root)
                path.unlink()

    def test_required_symlink_rejected_including_manifest(self):
        for name in ('review_schema_v2.json', 'packet_manifest.json'):
            with self.subTest(name=name):
                path = self.root/name; data = path.read_bytes(); path.unlink()
                path.symlink_to('/nonexistent-packet-target')
                with self.assertRaisesRegex(ValueError, 'regular non-symlink'):
                    verify(self.root)
                path.unlink(); path.write_bytes(data)

    def test_runtime_symlink_not_followed(self):
        (self.root/'.git').symlink_to('/nonexistent-runtime-target', target_is_directory=True)
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_required_directory_and_fifo_rejected_before_read(self):
        path = self.root/'review_schema_v2.json'; path.unlink(); path.mkdir()
        with self.assertRaisesRegex(ValueError, 'regular non-symlink'):
            verify(self.root)
        path.rmdir(); os.mkfifo(path)
        with self.assertRaisesRegex(ValueError, 'regular non-symlink'):
            verify(self.root)


if __name__ == '__main__':
    unittest.main()
