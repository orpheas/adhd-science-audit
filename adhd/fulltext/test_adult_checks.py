import unittest
from adult_checks import interaction, surveys


class AdultChecks(unittest.TestCase):
    def test_survey_overlap_and_rounding(self):
        rows,total=surveys()
        self.assertEqual(len(rows),20)
        self.assertEqual(sum(int(r[1]) for r in rows),int(total[1]))
        old=[r for r in rows if r[2]]
        self.assertEqual(len(old),10)
        self.assertEqual(sum(int(r[1]) for r in old),11422)
        self.assertEqual([r[0] for r in old if r[2]!=r[-1]],['Colombia'])

    def test_approximate_interactions(self):
        for source,omit,n,expected in [(4,(),8,.2664),(4,('Almeida',),7,.0604),(5,(),7,.0802)]:
            k,variance,beta,stat,p=interaction(source,omit)
            self.assertEqual(k,n)
            self.assertGreater(beta,0)
            self.assertAlmostEqual(p,expected,places=3)
