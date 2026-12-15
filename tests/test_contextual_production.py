"""Organizer workflow checks; no semantic annotation or production tracker changes."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import manage_contextual_production as workflow


class ProductionWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.release = self.root/'organizer'
        self.release.mkdir()
        entry, tracker, row, packet = workflow.context('batch_01')
        self.entry, self.tracker, self.row, self.packet = copy.deepcopy((entry, tracker, row, packet))
        self.row.update(completion_status='NOT_STARTED', workspace=None)
        self.context = patch.object(workflow, 'context', return_value=(self.entry,self.tracker,self.row,self.packet))
        self.context.start(); self.addCleanup(self.context.stop)
        self.location = patch.object(workflow, 'RELEASE', self.release)
        self.location.start(); self.addCleanup(self.location.stop)
        self.workspace = self.root/'fresh'

    def test_extract_exact_and_prevent_restart(self):
        result = workflow.start('batch_01', self.workspace)
        self.assertTrue(result['packet_validation']['passed'])
        self.assertEqual(len(list(self.workspace.iterdir())), 7)
        for p in self.workspace.iterdir():
            self.assertEqual(p.read_bytes(), (self.packet/p.name).read_bytes())
        self.assertEqual(self.row['completion_status'],'EXTRACTED_AWAITING_ANNOTATION')
        with self.assertRaises(ValueError):
            workflow.start('batch_01', self.workspace)
        with self.assertRaises(ValueError):
            workflow.start('batch_01', self.root/'another')

    def test_repository_workspace_rejected(self):
        with self.assertRaises(ValueError):
            workflow.start('batch_01', workflow.ROOT/'forbidden_annotation_workspace')

    def test_blank_return_rejected_without_completion(self):
        workflow.start('batch_01', self.workspace)
        (self.workspace/'batch_01_v2_1_scored.jsonl').write_bytes((self.workspace/'batch_01.jsonl').read_bytes())
        (self.workspace/'batch_01_v2_1_validation.json').write_text('{"passed":true}')
        with self.assertRaises(ValueError):
            workflow.collect('batch_01', self.workspace)
        self.assertFalse((self.release/'returned').exists())
        self.assertEqual(self.row['completion_status'],'EXTRACTED_AWAITING_ANNOTATION')

    def test_changed_source_rejected(self):
        workflow.start('batch_01', self.workspace)
        (self.workspace/'batch_01.jsonl').write_text('modified')
        with self.assertRaises(ValueError):
            workflow.collect('batch_01', self.workspace)

    def test_successful_collection_with_synthetic_validated_fixture(self):
        # A synthetic fixture, not labels on experimental records.
        from test_contextual_batch import BatchValidationTests, SCHEMA
        fixture = BatchValidationTests(); fixture.setUp()
        synthetic = self.root/'synthetic_packet'; synthetic.mkdir()
        (synthetic/'batch_01.jsonl').write_text(json.dumps(fixture.template)+'\n')
        (synthetic/'review_schema_v2.json').write_text(json.dumps(SCHEMA))
        manifest = {'files_sha256':{p.name:workflow.sha(p) for p in synthetic.iterdir()}}
        (synthetic/'packet_manifest.json').write_text(json.dumps(manifest))
        self.workspace.mkdir()
        for p in synthetic.iterdir():
            (self.workspace/p.name).write_bytes(p.read_bytes())
        (self.workspace/'batch_01_v2_1_scored.jsonl').write_text(json.dumps(fixture.row)+'\n')
        result = fixture.check()
        (self.workspace/'retry_validation.json').write_text(json.dumps(result))
        self.row.update(completion_status='EXTRACTED_AWAITING_ANNOTATION',workspace=str(self.workspace))
        with patch.object(workflow,'context',return_value=(self.entry,self.tracker,self.row,synthetic)):
            returned = workflow.collect('batch_01',self.workspace,'retry_validation.json')
            self.assertTrue(returned['validation']['passed'])
            self.assertEqual(self.row['completion_status'],'RETURNED_STRUCTURALLY_VALID')
            self.assertEqual((Path(returned['returned_directory'])/'batch_01_v2_1_scored.jsonl').read_bytes(),
                             (self.workspace/'batch_01_v2_1_scored.jsonl').read_bytes())
            with self.assertRaises(ValueError):
                workflow.collect('batch_01',self.workspace,'retry_validation.json')


if __name__ == '__main__':
    unittest.main()
