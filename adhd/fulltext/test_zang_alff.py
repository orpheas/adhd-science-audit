import unittest
import numpy as np
from zang_alff import peak, T, VOLUME


class FigureChecks(unittest.TestCase):
    def test_cap_transformation(self):
        caps = np.array([[10.,14.,14.,20.],[14.,20.,10.,14.]])
        self.assertLess(peak(caps)[0],0)
        self.assertGreater(peak(caps)[1],0)
        np.testing.assert_allclose(peak(caps), peak(3*caps+45))
        self.assertAlmostEqual(peak(caps)[0], -5/np.sqrt((12*4+11*9)/23*(1/13+1/12)))

    def test_volume(self):
        self.assertEqual(len(VOLUME),len(T))
        self.assertTrue(np.all(VOLUME % 27 == 0))
        self.assertEqual(VOLUME.sum()//27,343)
