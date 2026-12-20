import csv
import unittest
from cohort import classify, HERE


class CohortTest(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(classify(['< 0.05', '0.2']), 'any below .05')
        self.assertEqual(classify(['=.050', '>0.10']), 'none below .05')
        self.assertEqual(classify(['<0.20', '>0.01']), 'unknown')

    def test_registry(self):
        with (HERE/'trials.csv').open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(set(r['nct'] for r in rows)), len(rows))
        main = [r for r in rows if r['included']=='1']
        self.assertEqual(len(main),239)
        self.assertEqual(sum(r['posted']==r['linked']=='0' for r in main),43)
        for r in main:
            self.assertEqual(r['broad'],'1')
            self.assertEqual(r['purpose'],'TREATMENT')
            self.assertEqual(bool(int(r['linked'])),bool(r['mention_pmids'] or
                             r['derived_pmids'] or r['result_pmids']))
            self.assertEqual(classify(r['primary_p'].split(' | ')),r['screen'])
