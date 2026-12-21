import unittest
from task_fmri import BEHAVIOR, behavior_test, corr_p, critical_r, peterson, f


class TaskFMRI(unittest.TestCase):
    def test_behavior(self):
        for name,row in BEHAVIOR.items():
            if 'omissions' in name:
                self.assertGreater(abs(behavior_test(row).statistic),6)
                self.assertLess(abs(abs(behavior_test(row,True).statistic)-row[-1]),.15)
        self.assertEqual(behavior_test(BEHAVIOR['AT latency']).statistic,0)

    def test_correlations(self):
        self.assertAlmostEqual(corr_p(.73,12),.00703,places=5)
        self.assertAlmostEqual(corr_p(critical_r(12),12),.05)
        self.assertGreater(corr_p(.4,12),.19)
        self.assertEqual([round(corr_p(r,25),5) for r in (-.74,.55,-.79,.42)],
                         [.00002,.00439,0,.03659])

    def test_group_tests(self):
        self.assertAlmostEqual(f.sf(4.53,3,122),.00477,places=5)
        self.assertEqual([round(f.sf(x,1,17),3) for x in (8.904,6.904,6.713,6.507)],
                         [.008,.018,.019,.021])
        self.assertAlmostEqual(f.sf(6.5,1,27),.01678,places=5)
        self.assertEqual([round(p,3) for _,_,p in peterson()],[.507,.026,.003])
