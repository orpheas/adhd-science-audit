import unittest

from caudate import load
from eeg_validation import bounds


class EEGValidation(unittest.TestCase):
    def test_bounds(self):
        for other, limit in [(86, 5.05), (78, 10.61)]:
            paired, independent = bounds(88, other)
            self.assertLess(independent, paired)
            self.assertLess(paired, limit)
            # Tight paired case: one extra correct decision on k folds.
            k = (89-other)*8
            self.assertAlmostEqual(paired, k/(k*(400-k)/399)**.5)

    def test_signals(self):
        a, b, *models = load('eeg_matrices')
        self.assertEqual(len(models), 5)
        for row in [a, b, *models]:
            tn, fp, fn, tp = [int(row[k]) for k in ('tn','fp','fn','tp')]
            self.assertEqual(int(row['errors']), fp+fn)
            self.assertEqual((tn+fp, tp+fn), (2330,1843) if row['paper']=='Barua' else (3597,4561))
            self.assertEqual(float(row['accuracy']), round(100*(tp+tn)/(tn+fp+fn+tp),3))
            if row['paper']=='Attallah':
                self.assertLess(abs(float(row['table7_sensitivity'])-100*tn/(tn+fp)), .1)
                self.assertLess(abs(float(row['table7_specificity'])-100*tp/(tp+fn)), .1)
        rows = load('eeg_votes')
        self.assertEqual(len(rows), 26)
        self.assertTrue(all(float(r['ten_fold'])>float(r['loso']) for r in rows))
        for key, matrix in [('ten_fold',a), ('loso',b)]:
            self.assertEqual(max(float(r[key]) for r in rows), round(float(matrix['accuracy']),2))

    def test_channels(self):
        rows = load('eeg_subsets')
        for method, size in [('forward','14'), ('backward','11')]:
            group = [r for r in rows if r['method']==method]
            self.assertEqual(len(group),20)
            self.assertEqual(max(group,key=lambda r:float(r['f1']))['channels'],size)
