import unittest
from scipy.stats import t
from oddball import margin, load, MPH, ATX


class OddballTests(unittest.TestCase):
    def test_decisions(self):
        rows = load('oddball_tests')
        self.assertEqual(len(rows),16)
        for r in rows:
            p = 2*t.sf(abs(float(r['printed_t'])), int(r['n'])-1)
            self.assertAlmostEqual(p,float(r['paired_p']),places=6)
            self.assertLess(abs(p-float(r['printed_p'])),.001)
        self.assertCountEqual([(r['pmc'], r['outcome']) for r in rows if r['below_05']=='True'],
                              [(MPH,'CH10'), (ATX,'CH10'), (ATX,'CH22'),
                               (MPH,'CV target'), (MPH,'commission target')])
        self.assertEqual([r['outcome'] for r in rows if r['below_025']=='True'],['CH10','CH10'])

    def test_partition(self):
        rows = load('oddball_rates')
        self.assertEqual(len(rows),8)
        for r in rows:
            total = sum(float(r[k]) for k in ('accuracy','commission','omission'))
            self.assertAlmostEqual(total,float(r['total']))
            self.assertEqual(abs(total-float(r['expected']))<=.15, r['compatible']=='True')
        self.assertEqual(sum(r['compatible']=='False' for r in rows),6)

    def test_equivalence(self):
        rows = load('frontal_margins')
        self.assertEqual(len(rows),4)
        for r in rows:
            data = [r[k] for k in ('control_mean','control_sd','drug_mean','drug_sd')]
            calc = margin(r['pmc'],r['drug'],r['task'],int(r['n_per_group']),data)
            self.assertEqual({k:str(v) for k,v in calc.items()},r)
            self.assertGreater(calc['margin_in_control_sds'],.5)
