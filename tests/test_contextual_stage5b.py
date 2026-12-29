"""CPU-only agreement, sampling, preservation and held-workflow checks."""
import copy
from fractions import Fraction
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from prepare_contextual_stage5b import DEFAULT, STAGE5A, BASE, HOLD, SUPPORT, sample_audit_metadata
from prepare_contextual_stage5a import read, sha, blank_row
from validate_contextual_batch import jsonl, validate_batch
from verify_contextual_packet import verify
from assess_layer_localization_calibration import agreement
import manage_contextual_production as workflow


class AgreementArithmeticTests(unittest.TestCase):
    def test_known_nonperfect_kappa(self):
        r=agreement([False,False,True,True],[False,True,True,True],[False,True])
        self.assertEqual(r['raw_agreement'],.75);self.assertEqual(r['cohens_kappa'],.5)
        self.assertEqual(r['matrix_historical_rows_new_columns'],[[1,1],[0,2]])

    def test_single_category_kappa_undefined(self):
        r=agreement(['unmentioned']*12,['unmentioned']*12,['affirmed','denied','conflicting','unmentioned'])
        self.assertEqual(r['raw_agreement'],1);self.assertIsNone(r['cohens_kappa'])
        self.assertIsNotNone(r['kappa_undefined_reason'])

    def test_perfect_agreement_with_variation(self):
        r=agreement(['unclear','mixed','modern'],['unclear','mixed','modern'],['modern','premodern','mixed','unclear'])
        self.assertEqual(r['cohens_kappa'],1)

    def test_constant_opposite_marginals(self):
        r=agreement([False]*4,[True]*4,[False,True])
        self.assertEqual(r['raw_agreement'],0);self.assertEqual(r['cohens_kappa'],0)


class SamplingTests(unittest.TestCase):
    def setUp(self):
        self.metadata=read(DEFAULT/'reliability_audit/private/sampling_metadata.json')

    def test_balanced_and_calibration_excluded(self):
        from collections import Counter
        selected,probabilities,strata=sample_audit_metadata(self.metadata)
        byid={r['record_id']:r for r in self.metadata}
        self.assertEqual(len(selected),48);self.assertEqual(len(set(selected)),48)
        self.assertFalse(any(byid[r]['calibration_member'] for r in selected))
        counts=Counter(byid[r]['configuration'] for r in selected)
        self.assertEqual(sorted(counts.values()),[3]*8+[4]*6)
        self.assertEqual(len({(byid[r]['configuration'],byid[r]['family']) for r in selected}),48)

    def test_reproducible_and_input_order_invariant(self):
        a=sample_audit_metadata(self.metadata)
        self.assertEqual(a,sample_audit_metadata(list(reversed(self.metadata))))
        saved=read(DEFAULT/'reliability_audit/private/randomization.json')
        self.assertEqual(a[0],saved['selected_record_ids_in_packet_order'])

    def test_inclusion_probabilities(self):
        _,ps,_=sample_audit_metadata(self.metadata)
        self.assertEqual(len(ps),324)
        self.assertEqual(sum(Fraction(p['exact_unconditional']) for p in ps),48)
        self.assertEqual(sum(Fraction(p['exact_conditional']) for p in ps),48)
        for p in ps:
            self.assertEqual(Fraction(p['exact_unconditional']),Fraction(24,35*p['eligible_family_count']))
            self.assertEqual(Fraction(p['exact_conditional']),Fraction(p['configuration_quota'],5*p['eligible_family_count']))
            self.assertTrue(0<p['inclusion_probability_unconditional']<=1)

    def test_sampling_rejects_annotation_fields(self):
        contaminated=copy.deepcopy(self.metadata);contaminated[0]['stance']='unclear'
        with self.assertRaises(ValueError):sample_audit_metadata(contaminated)

    def test_config_and_family_design_under_other_seeds(self):
        from collections import Counter
        byid={r['record_id']:r for r in self.metadata}
        for seed in (1,3,42,20261217):
            selected,_,_=sample_audit_metadata(self.metadata,seed)
            self.assertEqual(sorted(Counter(byid[r]['configuration'] for r in selected).values()),[3]*8+[4]*6)
            self.assertFalse(set(selected)&{r['record_id'] for r in self.metadata if r['calibration_member']})


class DatasetIntegrityTests(unittest.TestCase):
    def test_consolidation_exact_and_complete(self):
        full=jsonl(DEFAULT/'dataset/consolidated_blinded_v2_1_scored.jsonl')
        prod=jsonl(STAGE5A/'production/consolidated_blinded_v2_1_scored.jsonl')
        hist=jsonl(DEFAULT/'historical/consolidated_blinded_v2_1_scored.jsonl')
        self.assertEqual(full,prod+hist);self.assertEqual(len({r['review_id'] for r in full}),336)
        original=[]
        for n in range(1,9):
            b=f'batch_{n:02d}';original+=jsonl(STAGE5A/'historical/release/returned'/b/(b+'_v2_1_scored.jsonl'))
        self.assertEqual(hist,original)
        mapping=jsonl(DEFAULT/'private/generation_mapping.jsonl')
        self.assertEqual(len({m['record_id'] for m in mapping}),336)
        self.assertEqual(sum(m['previous_calibration_member'] for m in mapping),12)
        self.assertFalse(any('condition' in r or 'configuration' in r or 'population' in r for r in full))

    def test_cohorts_confusions_and_kappa_exact(self):
        metrics=read(DEFAULT/'agreement/metrics.json');self.assertEqual(len(metrics),48)
        bykey={(r['cohort'],r['window'],r['dimension']):r for r in metrics}
        for r in metrics:
            mat=r['confusion_matrix_v2_rows_v2_1_columns'];n=r['n'];k=len(mat)
            self.assertEqual(sum(map(sum,mat)),n)
            agree=sum(mat[i][i] for i in range(k));self.assertEqual(agree,r['agree'])
            pe=sum((Fraction(sum(mat[i])*sum(row[i] for row in mat),n*n) for i in range(k)),Fraction())
            kap=None if pe==1 else float((Fraction(agree,n)-pe)/(1-pe))
            self.assertEqual(kap,r['cohens_kappa'])
            if r['cohort']=='all_96':
                a=bykey['noncalibration_84',r['window'],r['dimension']]['confusion_matrix_v2_rows_v2_1_columns']
                b=bykey['calibration_12',r['window'],r['dimension']]['confusion_matrix_v2_rows_v2_1_columns']
                self.assertEqual(mat,[[a[i][j]+b[i][j] for j in range(k)] for i in range(k)])

    def test_existing_artifacts_unchanged(self):
        manifest=read(DEFAULT/'private/preservation_manifest.json')
        for path,digest in manifest['existing_files_sha256'].items():self.assertEqual(sha(Path(path)),digest,path)

    def test_audit_public_packets_frozen_blank_fresh(self):
        mappings=jsonl(DEFAULT/'reliability_audit/private/review_mapping.jsonl');byid={m['review_id']:m for m in mappings}
        original_ids={m['review_id'] for m in jsonl(DEFAULT/'private/generation_mapping.jsonl')}
        self.assertFalse(set(byid)&original_ids)
        self.assertEqual(len(mappings),48);self.assertEqual(len(byid),48)
        for n in range(1,5):
            b=f'batch_{n:02d}';packet=DEFAULT/'reliability_audit/packets'/b
            self.assertEqual({p.name for p in packet.iterdir()},set(SUPPORT)|{'packet_manifest.json',b+'.jsonl'})
            self.assertTrue(verify(packet)['passed'])
            for name in SUPPORT:self.assertEqual((packet/name).read_bytes(),(BASE/'packets/batch_01'/name).read_bytes())
            for r in jsonl(packet/(b+'.jsonl')):
                self.assertEqual(r,blank_row(r['review_id'],read(Path(byid[r['review_id']]['record_path']))))


class AuditHoldTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.campaign=self.root/'organizer'
        shutil.copytree(DEFAULT/'reliability_audit',self.campaign)
        # Reconstruct the preparation hold in the disposable fixture after release.
        approval=self.campaign/'release/approval.json';a=read(approval)
        a.update(status=HOLD,approved_batches=[]);approval.write_text(json.dumps(a))
        index=self.campaign/'handoff_index.json';entries=read(index)
        for entry in entries:entry['status']=HOLD
        index.write_text(json.dumps(entries))
        self.before=(workflow.BASE,workflow.RELEASE);self.addCleanup(self.restore)
        workflow.configure_campaign(self.campaign);self.workspace=self.root/'reviewer'

    def restore(self):workflow.BASE,workflow.RELEASE=self.before

    def test_hold_blocks_start_and_collect(self):
        with self.assertRaises(ValueError):workflow.start('batch_01',self.workspace)
        with self.assertRaises(ValueError):workflow.collect('batch_01',self.workspace)
        self.assertFalse(self.workspace.exists());self.assertFalse((self.campaign/'release/returned').exists())

    def test_approval_alone_does_not_bypass_index_hold(self):
        p=self.campaign/'release/approval.json';r=read(p)
        r.update(status='APPROVED_FOR_ANNOTATION',approved_batches=['batch_01']);p.write_text(json.dumps(r))
        with self.assertRaises(ValueError):workflow.start('batch_01',self.workspace)
        self.assertFalse(self.workspace.exists())

    def test_preparation_snapshot_held_and_live_campaign_unstarted(self):
        base=DEFAULT/'reliability_audit'
        self.assertEqual(read(base/'preparation_validation.json')['status'],HOLD)
        self.assertEqual(read(self.campaign/'release/approval.json')['approved_batches'],[])
        self.assertTrue(all(r['status']==HOLD for r in read(self.campaign/'handoff_index.json')))
        self.assertTrue(all(r['completion_status']=='NOT_STARTED' and r['completed_records']==0 and r['workspace'] is None for r in read(base/'release/progress.json')['batches']))


if __name__=='__main__':unittest.main()
