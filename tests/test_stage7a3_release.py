"""No model loading or generation. Validate the prospective amendment and isolation."""
import copy
import unittest
from unittest.mock import patch
import stage7a3_release as r

class ReleaseTests(unittest.TestCase):
    def test_investigator_decision(self):
        r.validate_decision(r.read(r.APPROVAL))
        status=r.verify_lock()
        self.assertEqual(r.authorize('technical',status),r.PIN)
        self.assertEqual(r.prior.verify_lock()['independent_review'],'pending')
        self.assertEqual(status['independent_reviews_documented'],0)

    def test_reject_missing_or_altered_decision(self):
        for key,value in [('scope','production'),('approved',False),('panel_sha256','stale'),
                          ('screening_sha256','changed'),('accepted_ids',[]),('warnings',{}),
                          ('amendment_sha256','stale'),('independent_reviews_documented',2)]:
            with self.subTest(key=key),self.assertRaises(ValueError):
                r.validate_decision(dict(r.read(r.APPROVAL),**{key:value}))

    def test_reject_unauthorized(self):
        status=r.verify_lock()
        for mode in ('production','technical'):
            with self.assertRaises(ValueError):
                r.authorize(mode,dict(status,production_authorized=True))
        with self.assertRaises(ValueError):
            r.authorize('production',status)
        with self.assertRaises(ValueError):
            r.authorize('technical',dict(status,technical_authorized=False))
        with patch.object(r,'files',return_value={}):
            with self.assertRaises(ValueError):
                r.verify_lock()

    def test_disjoint(self):
        p=r.prior.check_plan()
        t=r.plan(True)
        r.disjoint(p,t)
        for k in ('prompt_text','prompt_id','sample_seed','record_id'):
            x=copy.deepcopy(t)
            x['records'][0][k]=p['records'][0][k]
            with self.assertRaises(ValueError):
                r.disjoint(p,x)
        self.assertEqual(set(r.NAMES),{'base','intact','candidate_only','candidate_removed','E7','only_8_10'})

    def test_schedule(self):
        p=r.prior.check_plan()
        schedule=r.read(r.D/'private/allocation.json')
        self.assertEqual(r.allocation(p),schedule)
        self.assertEqual(len(set(sum(schedule['repeat'],[]))),48)
        self.assertEqual(r.verify_no_production(),0)
