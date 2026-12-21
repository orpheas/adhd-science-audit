import unittest
from structural import WAVES, SEX, area_tests, retention, f_range, fisher_exact


class Structural(unittest.TestCase):
    def test_area(self):
        self.assertEqual(sum(map(sum,WAVES)),837)
        rows = list(area_tests())
        self.assertEqual(len(rows),10)
        self.assertTrue(all(p < .01 for _,_,p in rows))
        self.assertEqual([t for t,v,_ in rows if round(v,1)!=t],[4.1,2.9])

    def test_outcomes(self):
        self.assertAlmostEqual(fisher_exact(SEX).pvalue,.03134,places=5)

    def test_selection(self):
        for a,b,expected in [(59,80,.000812),(51,66,.008141)]:
            x,y,p = retention(a,b)
            self.assertLess(x,y)
            self.assertAlmostEqual(p,expected,places=6)

    def test_printed_precision(self):
        for value,df,bound in [(6.67,47,.0125),(5.80,43,.02),(6.45,43,.01)]:
            low,_,high = f_range(value,df)
            self.assertGreater(low,bound)
            self.assertLess(high,.05)
