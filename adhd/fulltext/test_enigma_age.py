import unittest
from enigma_age import ages, bh, contrasts, INTERACTION, OVERALL, symptom_sites, symptoms
from enigma_sites import volumes, summarize, precision


class EnigmaTests(unittest.TestCase):
    def test_age(self):
        groups = ages()
        ps = OVERALL+[p for group in groups.values() for _,_,p in group.values()]
        self.assertEqual(len(ps),32)
        self.assertEqual(sum(p<=bh(ps) for p in ps),13)
        self.assertEqual(bh(INTERACTION),0)
        self.assertEqual([sum(contrasts(g)[3]<m for g in groups.values())
                          for m in (.1,.2)],[0,6])
        self.assertAlmostEqual(contrasts(groups['Amygdala'])[2],.861,3)
        self.assertAlmostEqual(precision(80,590)[1],.358,3)

    def test_sites(self):
        rows = volumes()
        self.assertEqual(sum(map(len,rows.values())),167)
        for sites,target in zip(rows.values(),[-.11,-.15,-.11,-.05,.01,-.11,-.02,-.12],strict=True):
            self.assertAlmostEqual(summarize(list(sites.values()))[0],target,delta=.01)

    def test_plot(self):
        sites = symptom_sites()
        self.assertEqual(len(sites),16)
        self.assertAlmostEqual(symptoms(sites)[0],.08,2)
        del sites['UKA']
        self.assertLess(symptoms(sites)[1],0)
