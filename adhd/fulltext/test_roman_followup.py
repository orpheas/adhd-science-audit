import unittest
from collections import Counter
from caudate import load
from roman_reviews import compatible


class Followup(unittest.TestCase):
    def test_slices(self):
        rows = load('roman_figure')
        self.assertEqual(len(rows),60)
        for panel,side,lo,hi in [('b','left',13.8,16.1),('c','right',24,25.6)]:
            selected = [r for r in rows if r['panel']==panel and r['side']==side]
            self.assertEqual(len(selected),12)
            for r in selected:
                self.assertTrue(lo<float(r['nearest_blue_mm'])<hi)
                self.assertGreater(float(r['corr']),.87)
        self.assertEqual(sum(bool(r['nearest_blue_mm']) for r in rows),24)

    def test_counts(self):
        self.assertFalse(compatible(12,54))
        self.assertTrue(compatible(13,54))
        self.assertTrue(compatible(8,13))
        rows = load('roman_reviews')
        self.assertEqual(len(rows),244)
        self.assertEqual(sum(r['rounding']=='unscored' for r in rows),22)
        self.assertEqual(Counter(r['review'] for r in rows if r['rounding']=='incompatible'),
                         {'Gao':1,'Yu':3})
