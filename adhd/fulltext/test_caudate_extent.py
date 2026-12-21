import unittest
from caudate import load
from caudate_extent import extent


class Extent(unittest.TestCase):
    def test_connections_and_radius(self):
        points = {(i,0,0) for i in range(5,12)} | {(12,1,1)}
        for neighbors,size in [(6,7),(26,8)]:
            row = extent(points,(0,0,0),neighbors)
            self.assertEqual(row['largest_local'],size)
            self.assertEqual(row['at_peak'],0)
            self.assertEqual(row['clusters_ge7'],1)

    def test_intersections(self):
        rows = load('caudate_extent')
        for n in ('6','26'):
            strict = [r for r in rows if r['neighbors']==n and r['p']=='0.001']
            self.assertEqual(len(strict),38)
            self.assertTrue(all(r['clusters_ge7']=='0' for r in strict))
            relaxed = [r for r in rows if r['neighbors']==n and r['p']=='0.005']
            self.assertEqual(len(relaxed),38)
            for r in relaxed:
                lost = r['scenario'] in ('omit Tamboer et al. 2015','omit Yang et al. 2007')
                self.assertEqual(int(r['at_peak']),0 if lost else 14)
                self.assertEqual(int(r['clusters_ge7']),0 if lost else 1)

    def test_peaks(self):
        rows = load('caudate_peaks')
        self.assertEqual(len(rows),23)
        self.assertEqual(sum(float(r['nearest_mm'])<=2 for r in rows),22)
        self.assertEqual(sum(float(r['nearest_retained_mm'])<=2 for r in rows),17)
