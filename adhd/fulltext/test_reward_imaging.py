import unittest
from reward_imaging import change, PET, meta, interactions, percent_p, corr_p


class RewardImaging(unittest.TestCase):
    def test_wang(self):
        self.assertEqual([round(change(*x)[2],2) for x in PET.values()],[.15,.10,.08])
        self.assertGreater(percent_p(),.45)
        self.assertLess(percent_p(True),.01)

    def test_interactions(self):
        self.assertEqual([round(x,3) for x in interactions()],[.086,.007,.014])

    def test_volkow(self):
        self.assertGreater(corr_p(.275,86),.01)
        self.assertLess(corr_p(.265,86),.05)
        self.assertLess(corr_p(.695,20),.001)
        self.assertGreater(corr_p(.505,20),.05/3)

    def test_meta(self):
        for d,z in ((.48,3.97),(.58,4.13)):
            p,lo,hi = meta(d,z)
            self.assertLess(p,.0001)
            self.assertTrue(0<lo<d<hi)
