from statistics import median
import unittest
from substance import inputs, pool, compatible, null_count, molina


class SubstanceChecks(unittest.TestCase):
    def test_published_diamonds(self):
        groups = inputs()
        self.assertEqual([len(groups[i]) for i in range(1,9)], [9,12,5,11,7,9,5,6])
        for i, target in enumerate([2.08,2.82,1.27,1.74,2.78,1.58,2.05,2.64],1):
            self.assertAlmostEqual(pool(groups[i])[0],target,delta=.01)

    def test_dependence_on_one_row(self):
        rows = inputs()[7]
        self.assertEqual([r[0] for r in rows if pool([x for x in rows if x!=r])[1]<=1],
                         ['Lambert05'])
        v = [x[2] for x in rows]
        self.assertEqual([null_count(rows,f(v)) for f in (min,median)], [3,26])

    def test_cells(self):
        self.assertEqual(list(compatible(147,73,(1.57,.82,3.03))), [(45,16)])
        self.assertEqual([round(x[2][0],2) for x in molina()], [1.28,1.78])
