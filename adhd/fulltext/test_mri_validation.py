import unittest

from caudate import load
from mri_validation import errors


class MRIValidation(unittest.TestCase):
    def test_denominators(self):
        rows = load('mri_hsieh')
        self.assertEqual(len({(r['model'], r['features']) for r in rows}), 35)
        self.assertEqual(len(rows), 35)
        for r in rows:
            a, b = int(r['first_correct']), int(r['second_correct'])
            n, m = (190,180) if r['model']=='2D-CNN' else (180,190)
            self.assertLess(abs(100*a/n-float(r['sensitivity'])), .01)
            self.assertLess(abs(100*b/m-float(r['specificity'])), .01)
            self.assertLess(abs(100*(a+b)/370-float(r['accuracy'])), .01)

    def test_supplement(self):
        rows = load('mri_zhou')
        self.assertEqual(len(rows), 75)
        duplicates = [r for r in rows if r['repeats_row']]
        self.assertEqual(len(duplicates), 15)
        for row in duplicates:
            original = rows[int(row['repeats_row'])-3]
            self.assertTrue(row['comparator'].startswith('smri '))
            for key in ('metric','comparator','baseline','baseline_sd','statistic','p'):
                self.assertEqual(row[key],original[key])
        tri = {r['metric']:r for r in rows if r['comparator']=='rsfMRI + DTI'}
        self.assertLess(float(tri['AUC']['p']), .01)
        self.assertGreater(float(tri['ACC']['p']), .2)
        self.assertLess(float(tri['Sensitivity']['difference']), -.02)

    def test_increment(self):
        self.assertEqual(errors(.926), {12})
        self.assertEqual(errors(.944), {9})
        rows = load('mri_oztekin')
        self.assertEqual(len(rows), 10)
        self.assertEqual(min(float(r['paired_p']) for r in rows), .25)
