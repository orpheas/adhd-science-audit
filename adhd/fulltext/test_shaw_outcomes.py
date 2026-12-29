import unittest
from shaw_outcomes import splits, partitions, regional


class ShawResults(unittest.TestCase):
    def test_comparators(self):
        self.assertEqual(list(splits()), [((29,19,1),(17,9,1))])
        for direct,baseline in splits():
            self.assertEqual(sum(direct)+sum(baseline),76)
            self.assertEqual(direct[0]+sum(baseline[:2]),55)

    def test_four_domains(self):
        self.assertEqual(len(list(partitions())),3)
        for drug,a,s,job in partitions():
            self.assertEqual((drug,job),((12,18),(1,3)))
            self.assertEqual(a[1]+s[1],8)

    def test_regions(self):
        self.assertEqual(len(set(regional())),2)
        for ((eu,n),(na,m)),((eu2,n2),(na2,m2)) in regional():
            self.assertEqual((eu+eu2,n+n2,na+na2,m+m2),(6,7,11,22))
            self.assertTrue(0 <= eu <= n and 0 <= na <= m)
            self.assertGreater(eu/n,na/m)
            self.assertGreater(eu2/n2,na2/m2)
