import unittest
from imaging_metrics import wang, sun, alves, overlap

class MetricTests(unittest.TestCase):
    def test_tables(self):
        for row in wang():
            self.assertLess(row['maximum'],.00001)
            self.assertEqual(round(row['percent_as_count'],3),row['reported'])
        self.assertEqual(sun(40,28),[])
        self.assertEqual(sun(28,40),[(23,35)])
        self.assertEqual([r['model'] for r in alves() if abs(r['reported']-r['reconstructed'])>.001],['CNN'])

    def test_overlap(self):
        for r in overlap():
            q=r['mean_overlap_pct']/100
            self.assertAlmostEqual(100*q+(1-q)*r['required_elsewhere_pct'],r['reported'],places=2)
