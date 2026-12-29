import unittest
from survey_recheck import combine, prediction


class SurveyChecks(unittest.TestCase):
    def test_rounding(self):
        false_positive = .687 / (414.1*.313+.687)
        self.assertEqual(round(false_positive*100,1), .5)
        self.assertEqual([round(prediction(p,.687,false_positive)*100,1)
                          for p in [.01,.03,.06,.09,.12]], [56.8,80.1,89.3,92.8,94.7])

    def test_case_weighting(self):
        values = combine([.51,.49],[.118,.054],[(.546,.330),(.440,.268),(.356,.237)])
        self.assertEqual([round(x*100,2) for x in values], [8.66,48,38.75,31.97])
