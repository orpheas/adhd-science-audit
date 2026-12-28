import unittest
from family_screening import cook, kessler


class FullArticleTests(unittest.TestCase):
    def test_family_counts(self):
        cells, chi, p, trios, bound = cook()
        self.assertEqual(cells, (12,72,27,57))
        self.assertAlmostEqual(chi, 7.51, 2)
        self.assertAlmostEqual(p, .006, 3)
        self.assertAlmostEqual(trios, .00936, 5)
        self.assertAlmostEqual(bound, .02266, 5)

    def test_screening_rules(self):
        auc, sens, spec, binary = kessler()
        self.assertAlmostEqual(auc, .90, 2)
        self.assertAlmostEqual(sens, .649, 3)
        self.assertAlmostEqual(spec, .940, 3)
        self.assertAlmostEqual(binary, .79, 2)
