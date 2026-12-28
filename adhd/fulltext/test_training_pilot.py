import unittest
from training_pilot import PANELS, check


class TrainingPilot(unittest.TestCase):
    def test_plotted_scores(self):
        for name,expected in [('Span board sum',(1.96,.39)),('Raven',(6.86,.57))]:
            a,b,p,welch,hits,total = check(*PANELS[name])
            factor = 2 if name.startswith('Span') else 1
            self.assertEqual((round(a/factor,2),round(b/factor,2)),expected)
            self.assertEqual((hits,total),(14,3432))
            self.assertEqual(round(p,3),.001)
            self.assertLess(welch,.006)

    def test_movement_omissions(self):
        a,b = PANELS['Head movements']
        self.assertEqual((len(a),len(b)),(5,7))
        self.assertLess(max(a),min(b))
        self.assertEqual(check(a,b)[-2:],(1,792))
