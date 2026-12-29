import unittest
from polanczyk import COUNTS, P, holm


class RegionalTests(unittest.TestCase):
    def test_partition(self):
        self.assertEqual(sum(COUNTS),102)
        self.assertEqual(len(P),len(COUNTS)-1)

    def test_contrasts(self):
        self.assertEqual(holm(P),[.15,.06,1,1,1,1])
        self.assertAlmostEqual(holm([.005]+P[2:]+[.03])[0],.03)
