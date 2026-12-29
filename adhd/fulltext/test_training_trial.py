import unittest

from training_trial import SPAN, holm, tipping, welch


class TrainingTrialTests(unittest.TestCase):
    def test_primary(self):
        for row, expected in zip(SPAN[1:], [(0.94,.00186,1.59429),(.96,.00338,2.43)], strict=True):
            diff, lower, upper, p = welch(*row)
            self.assertTrue(0 < lower < diff < upper)
            for x, y in zip([diff,p,tipping(*row)], expected, strict=True):
                self.assertAlmostEqual(x, y, places=5)

    def test_holm_running_max_and_cap(self):
        self.assertEqual(holm({'b':.004, 'c':.97, 'a':.002, 'd':.99}),
                         {'a':.008, 'b':.012, 'c':1., 'd':1.})
        self.assertEqual(holm({'a':.002, 'b':.003}), {'a':.004, 'b':.004})
