import unittest
from diffusion import TRACTS, bh, R, N, partial, contrast, motion


class Diffusion(unittest.TestCase):
    def test_tracts(self):
        self.assertEqual(len(TRACTS),9)
        self.assertEqual(bh(TRACTS),[])
        self.assertEqual(bh([.03,.04,.5],.06),[.03,.04])

    def test_motion(self):
        p,d,(lo,hi) = motion()
        self.assertAlmostEqual(p,.186,places=3)
        self.assertAlmostEqual(d,-.453,places=3)
        self.assertLess(lo,-1)
        self.assertGreater(hi,0)

    def test_correlations(self):
        self.assertEqual(sum(map(len,R)),44)
        for shift in (-.0005,0,.0005):
            hits = [r for row in R for r,n in zip(row,N)
                    if partial(r+shift,n)<.05/44]
            self.assertEqual(hits,[-.265,.242])

    def test_group_contrasts(self):
        self.assertAlmostEqual(contrast(-.179,90,-.288,100),.442,places=3)
        self.assertAlmostEqual(contrast(.283,88,.032,102),.085,places=3)
