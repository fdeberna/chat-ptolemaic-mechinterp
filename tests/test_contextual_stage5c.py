"""CPU-only release gates and disposable workflow checks; no audit annotation."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import manage_contextual_production as workflow
from verify_contextual_packet import verify
from validate_contextual_batch import jsonl, validate_batch

CAMPAIGN = ROOT/'results/adapter_ablation/layer_localization_stage2/stage5b_v2_1_closeout_20261216/reliability_audit'
BATCHES = [f'batch_{n:02d}' for n in range(1, 5)]
def read(p): return json.loads(p.read_text())


class ReleaseTests(unittest.TestCase):
    def test_exact_live_release_unstarted(self):
        approval = read(CAMPAIGN/'release/approval.json')
        self.assertEqual(approval['status'], 'APPROVED_FOR_ANNOTATION')
        self.assertEqual(approval['approved_batches'], BATCHES)
        self.assertTrue(approval['fresh_independent_sessions_required'])
        self.assertTrue(approval['repair_provenance_preservation_required'])
        index = read(CAMPAIGN/'handoff_index.json')
        self.assertEqual([r['batch'] for r in index], [b+'.jsonl' for b in BATCHES])
        tracker = read(CAMPAIGN/'release/progress.json')
        self.assertEqual([r['batch'] for r in tracker['batches']], BATCHES)
        for r in index: self.assertEqual(r['status'], 'APPROVED_FOR_ANNOTATION')
        for r in tracker['batches']:
            self.assertEqual(r['release_status'], 'APPROVED_FOR_ANNOTATION')
            self.assertEqual(r['completion_status'], 'NOT_STARTED')
            self.assertEqual(r['completed_records'], 0)
            self.assertIsNone(r['workspace'])
        self.assertFalse((CAMPAIGN/'release/returned').exists())

    def test_all_four_integrity_start_and_collection_gates(self):
        original = workflow.BASE, workflow.RELEASE
        try:
            with tempfile.TemporaryDirectory(prefix='stage5ca-test-') as temp:
                base = Path(temp)/'organizer'
                shutil.copytree(CAMPAIGN, base, ignore=shutil.ignore_patterns('private'))
                workflow.configure_campaign(base)
                for batch in BATCHES:
                    packet = base/'packets'/batch
                    self.assertTrue(verify(packet)['passed'])
                    workspace = Path(temp)/batch
                    self.assertTrue(workflow.start(batch, workspace)['packet_validation']['passed'])
                    self.assertEqual(len(list(workspace.iterdir())), 7)
                    result = subprocess.run([sys.executable, '-B', 'verify_packet.py'], cwd=workspace, capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertTrue(json.loads(result.stdout)['passed'])
                    # Deliberately blank output: exercise the real collector gate without assigning labels.
                    scored = workspace/(batch+'_v2_1_scored.jsonl')
                    shutil.copyfile(workspace/(batch+'.jsonl'), scored)
                    validation = validate_batch(jsonl(scored), jsonl(scored), read(workspace/'review_schema_v2.json'))
                    self.assertFalse(validation['passed'])
                    (workspace/(batch+'_v2_1_validation.json')).write_text(json.dumps(validation))
                    with self.assertRaisesRegex(ValueError, 'Completed batch invalid'):
                        workflow.collect(batch, workspace)
                    with self.assertRaises(ValueError): workflow.start(batch, Path(temp)/(batch+'-again'))
                with self.assertRaises(ValueError): workflow.context('batch_05')
                self.assertFalse((base/'release/returned').exists())
        finally:
            workflow.BASE, workflow.RELEASE = original

    def test_frozen_files_and_preservation(self):
        snapshot = read(CAMPAIGN/'release/stage5ca_preservation.json')
        for relative, digest in snapshot['protected_sha256'].items():
            self.assertEqual(workflow.sha(CAMPAIGN/relative), digest, relative)


if __name__ == '__main__': unittest.main()
