import unittest
from resting import PREDICTIONS, check, motion, tomasi, f


class Resting(unittest.TestCase):
    def test_classifier(self):
        rows = [check(r) for r in PREDICTIONS]
        self.assertEqual([(r[2],r[3]) for r in rows],
                         [(39,40),(41,43),(32,34),(39,43),(38,36),(41,45)])
        self.assertGreater(rows[0][-1][0],1)
        self.assertTrue(all(max(map(abs,r[-1]))<.062 for r in rows[1:]))

    def test_motion(self):
        low,_,high = motion(.38,.27,.50,.43,.01)
        self.assertTrue(low<.29<high)
        for pooled in [True,False]:
            low,p,high = motion(.091,.073,.066,.063,.001,pooled)
            self.assertTrue(.19<low<p<high<.245)

    def test_demographics(self):
        self.assertEqual(tomasi(),[(197,50),(162,142)])
        self.assertAlmostEqual(f.sf(.99,2,54),.3782,places=4)

    def test_subgroup_and_figure_checks(self):
        from pathlib import Path
        from imaging_recheck import medication_counts, output
        from wang_figure import ROWS, reconstruct, report
        self.assertEqual(medication_counts(), ((174, 182), 187, 60))
        self.assertEqual(len(ROWS), 11)
        self.assertTrue(all(reconstruct(r)[0]*r[-1]>0 for r in ROWS))
        self.assertEqual(sum(abs(reconstruct(r)[0]-r[-1])<.1 for r in ROWS), 10)
        for file, text in [('imaging_recheck.txt',output()), ('wang_figure.csv',report())]:
            self.assertEqual(Path(__file__).with_name(file).read_text(), text)
