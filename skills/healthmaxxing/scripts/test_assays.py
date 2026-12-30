"""Offline regression tests, no network or data writes."""
import unittest
from datetime import date
import assays as a

class Pilot(unittest.TestCase):
    def test_select(self):
        self.assertEqual(a.lookup('chocolate','spinnaker-colombia')['status'],'choose')
        d=a.lookup('chocolate','spinnaker-colombia-2025',analyte='cadmium')
        self.assertEqual([x['value'] for x in d['results']],[.23])
        self.assertEqual(a.lookup('chocolate','spinnaker-colombia-2024')['results'][0]['value'],.22)
    def test_scope(self):
        for kwargs,status in [(dict(market='US'),'market_unconfirmed'),(dict(lot='ABC'),'lot_unconfirmed'),(dict(analyte='lead'),'analyte_not_indexed')]:
            self.assertEqual(a.lookup('water','vittel',**kwargs),{'status':status})
        self.assertEqual(a.lookup('water','unknown')['status'],'not_indexed')
    def test_limits(self):
        for cat,key,analyte,op,val in [('water','cristaline','TFA','below_loq',50),('chocolate','spinnaker-belize-2025','lead','lt',.01),('water','premium-waters-riverside','lead','ND',None)]:
            row=a.lookup(cat,key,analyte=analyte)['results'][0]
            self.assertEqual((row['op'],row['value']),(op,val))
    def test_review(self):
        self.assertEqual(a.lookup('water','SPA',today=date.max)['status'],'review_due')
        self.assertEqual(a.lookup('water','SPA',today=date.min)['status'],'reference_only')
    def test_bad_rows(self):
        for patch in [dict(unit='mg/kg'),dict(value=-1),dict(op='ND',value=0)]:
            d=a.load(a.ROOT/'water/vittel.json')
            d['results'][0].update(patch)
            with self.assertRaises(ValueError): a.validate(d)
        d=a.load(a.ROOT/'water/vittel.json')
        d['results']*=2
        with self.assertRaises(ValueError): a.validate(d)
if __name__=='__main__':
    unittest.main()
