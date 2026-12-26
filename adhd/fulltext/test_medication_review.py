import unittest
from caudate import load
from medication_review import exact


class MedicationReview(unittest.TestCase):
    def test_comparators(self):
        rows=load('medication_review')
        self.assertEqual(len(rows),23)
        self.assertEqual(sum(int(r['adhd_arm']) for r in rows),436)
        self.assertEqual(sum(int(r['comparison_n']) for r in rows),209)
        mn=[r for r in rows if r['review_label']=='MN']
        self.assertEqual([r['matched_pmid'] for r in mn],['24179746','25379431'])
        self.assertEqual(sum(int(r['comparison_n']) for r in mn),32)
        checked=[r for r in rows if r['matched_pmid']]
        self.assertEqual(len(checked),4)
        self.assertEqual(sum(r['matched_pmid']!=r['reference_pmid'] for r in checked),3)

    def test_pairs(self):
        self.assertEqual(exact(3,0),.25)
        self.assertEqual(exact(3,6),.25)
        self.assertEqual(exact(3,3),1.)
        rows=load('grazioli_pairs')
        self.assertEqual([int(r['nonzero_pairs']) for r in rows if r['fits']=='True'],[14,16,13])
        for r in rows:
            self.assertAlmostEqual(exact(int(r['nonzero_pairs']),int(r['W'])),float(r['exact_p']))
