"""Stage 5A integrity/workflow regressions; never annotate experimental records."""
import copy
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import manage_contextual_production as workflow
from prepare_contextual_stage5a import DEFAULT, BASE, SUPPORT, blank_row, sha
from validate_contextual_batch import jsonl, validate_batch
from verify_contextual_packet import verify


class Stage5AIntegrityTests(unittest.TestCase):
    def test_production_closeout_and_original_records_preserved(self):
        result=json.loads((DEFAULT/'production/closeout_validation.json').read_text())
        self.assertTrue(result['passed']);self.assertEqual(result['unique_records'],240)
        rows=jsonl(DEFAULT/'production/consolidated_blinded_v2_1_scored.jsonl')
        original=[]
        for n in range(1,21):
            b=f'batch_{n:02d}'
            original+=jsonl(BASE/'production_release/returned'/b/(b+'_v2_1_scored.jsonl'))
        self.assertEqual(rows,original)
        self.assertEqual(len({r['review_id'] for r in rows}),240)
        self.assertTrue(all(r['frozen_cli_validation_passed'] for r in result['batches']))

    def test_historical_source_coverage_blanks_and_fresh_ids(self):
        mapping=jsonl(DEFAULT/'historical/private/review_mapping.jsonl')
        old=jsonl(BASE.parent/'postrun_annotation/private/review_mapping.jsonl')
        rows=[]
        for n in range(1,9):
            batch=f'batch_{n:02d}';packet=DEFAULT/'historical/packets'/batch
            self.assertTrue(verify(packet)['passed']);rs=jsonl(packet/(batch+'.jsonl'))
            self.assertEqual(len(rs),12)
            for r in rs:
                m=next(m for m in mapping if m['review_id']==r['review_id'])
                self.assertEqual(r,blank_row(r['review_id'],json.loads(Path(m['record_path']).read_text())))
            rows+=rs
        self.assertEqual(len(rows),96);self.assertEqual(len({m['record_id'] for m in mapping}),96)
        self.assertFalse({r['review_id'] for r in rows}&{r['review_id'] for r in old})
        self.assertEqual(sum(m['previous_calibration_member'] for m in mapping),12)
        self.assertEqual(len({m['original_review_id'] for m in mapping}),96)
        self.assertEqual(len({m['original_historical_source']['path'] for m in mapping}),96)

    def test_global_randomization_reproducible(self):
        import random
        saved=json.loads((DEFAULT/'historical/private/randomization.json').read_text())
        ids=sorted(saved['global_record_order']);random.Random(saved['shuffle_seed']).shuffle(ids)
        self.assertEqual(ids,saved['global_record_order'])
        mapping=jsonl(DEFAULT/'historical/private/review_mapping.jsonl')
        self.assertEqual(ids,[m['record_id'] for m in mapping])

    def test_packets_exact_allowlist_and_frozen_support(self):
        for n in range(1,9):
            b=f'batch_{n:02d}';packet=DEFAULT/'historical/packets'/b
            self.assertEqual({p.name for p in packet.iterdir()},set(SUPPORT)|{'packet_manifest.json',b+'.jsonl'})
            for name in SUPPORT:
                self.assertEqual((packet/name).read_bytes(),(BASE/'packets/batch_01'/name).read_bytes())

    def test_repair_evidence_distinguishes_reconstructibility(self):
        incidents=json.loads((DEFAULT/'production/repair_incidents.json').read_text())
        a,b=incidents
        self.assertEqual(a['batch'],'batch_08');self.assertTrue(a['serialization_only_repair_confirmed'])
        self.assertTrue(a['failed_report_reproduced']);self.assertEqual(len(a['exact_reconstructed_changes']),3)
        self.assertEqual(b['batch'],'batch_17');self.assertFalse(b['serialization_only_repair_confirmed'])
        self.assertEqual(b['exact_reconstructed_changes'],[])

    def test_population_and_source_preservation(self):
        pop=json.loads((DEFAULT/'population_validation.json').read_text())
        self.assertEqual((pop['production'],pop['historical'],pop['union'],pop['production_historical_overlap']),(240,96,336,0))
        protected=json.loads((DEFAULT/'private/source_preservation.json').read_text())
        for path,digest in protected['preexisting_files_sha256'].items():self.assertEqual(sha(Path(path)),digest,path)

    def test_real_historical_tracker_consistent_with_lifecycle(self):
        tracker=json.loads((DEFAULT/'historical/release/progress.json').read_text())
        self.assertEqual(len(tracker['batches']),8)
        for row in tracker['batches']:
            if row['completion_status']=='NOT_STARTED':
                self.assertEqual(row['completed_records'],0)
                self.assertIsNone(row['workspace'])
            elif row['completion_status']=='EXTRACTED_AWAITING_ANNOTATION':
                self.assertEqual(row['completed_records'],0)
                self.assertIsInstance(row['workspace'],str)
            else:
                self.assertEqual(row['completion_status'],'RETURNED_STRUCTURALLY_VALID')
                self.assertEqual(row['completed_records'],12)
                returned=Path(row['returned_directory'])
                for name,digest in row['returned_sha256'].items():
                    self.assertEqual(sha(returned/name),digest)


class HistoricalWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.campaign=self.root/'organizer'
        shutil.copytree(DEFAULT/'historical',self.campaign,ignore=shutil.ignore_patterns('returned'))
        # Exercise a fresh attempt in the disposable fixture regardless of live campaign progress.
        progress=self.campaign/'release/progress.json'
        tracker=json.loads(progress.read_text())
        for row in tracker['batches']:
            row.update(completion_status='NOT_STARTED',completed_records=0,workspace=None)
            for field in ('returned_directory','returned_sha256','collected_at','extracted_at'):
                row.pop(field,None)
        progress.write_text(json.dumps(tracker))
        self.old_base,self.old_release=workflow.BASE,workflow.RELEASE
        self.addCleanup(self.restore)
        workflow.configure_campaign(self.campaign)
        self.workspace=self.root/'reviewer'

    def restore(self):
        workflow.BASE,workflow.RELEASE=self.old_base,self.old_release

    def test_campaign_selection_and_authorized_range(self):
        entry,tracker,row,packet=workflow.context('batch_01')
        self.assertEqual(packet,self.campaign/'packets/batch_01')
        self.assertEqual(workflow.RELEASE,self.campaign/'release')
        with self.assertRaises(ValueError):workflow.context('batch_09')
        with self.assertRaises(ValueError):workflow.context('batch_21')

    def test_extract_only_public_files_and_blank_collect_refused(self):
        result=workflow.start('batch_01',self.workspace)
        self.assertTrue(result['packet_validation']['passed'])
        self.assertEqual(len(list(self.workspace.iterdir())),7)
        self.assertFalse((self.workspace/'private').exists())
        for file in self.workspace.iterdir():self.assertEqual(file.read_bytes(),(self.campaign/'packets/batch_01'/file.name).read_bytes())
        (self.workspace/'batch_01_v2_1_scored.jsonl').write_bytes((self.workspace/'batch_01.jsonl').read_bytes())
        (self.workspace/'batch_01_v2_1_validation.json').write_text('{"passed":true}')
        with self.assertRaises(ValueError):workflow.collect('batch_01',self.workspace)
        self.assertFalse((self.campaign/'release/returned').exists())
        with self.assertRaises(ValueError):workflow.start('batch_01',self.root/'second')

    def test_new_campaign_changed_support_rejected(self):
        (self.campaign/'packets/batch_01/review_protocol_v2_1.md').write_text('changed')
        with self.assertRaises(ValueError):workflow.start('batch_01',self.workspace)
        self.assertFalse(self.workspace.exists())


if __name__=='__main__':unittest.main()
