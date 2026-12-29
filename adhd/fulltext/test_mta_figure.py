import unittest
from mta_figure import compare, score


class MtaFigure(unittest.TestCase):
    def test_scale_and_bound(self):
        self.assertEqual(score(50, 435, 50), 2.5)
        self.assertEqual(score(50, 435, 435), .5)
        printed, high, low, lower, upper, omitted = compare(0)
        self.assertAlmostEqual(printed, 1.435)
        self.assertTrue(lower < low < high < upper < printed-.005)
        self.assertEqual(omitted, 23)
        self.assertLess(compare(0, 10)[4], printed-.005)

    def test_other_arms(self):
        for arm in (1, 2, 3):
            printed, high, low, *_ = compare(arm, 0)
            self.assertTrue(low < printed < high)
