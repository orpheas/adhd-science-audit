import unittest
from caudate import load
from molecular_imaging import plots


class MolecularImaging(unittest.TestCase):
    def test_counts(self):
        rows = load('kautzky_counts')
        self.assertEqual(len(rows),29)
        self.assertEqual([r['variant'] for r in rows if r['adds_up']=='False'],
                         ['HTR1A rs6295','HTR1A rs10042486'])
        self.assertEqual([r['variant'] for r in rows if r['control_n']!='22'],
                         ['HTR2A rs6561333'])
        for row in rows:
            for group,key in [('adhd','adhd'),('control','controls')]:
                a,b,c = map(int,row[key].split('/'))
                self.assertAlmostEqual((b+2*c)/(a+b+c),float(row[group+'_minor']),6)

    def test_rounding(self):
        rows=load('kautzky_tests')
        self.assertEqual([(r['variant'],r['source']) for r in rows if float(r['low_p'])>.001],
                         [('rs1328684','Table 3'),('rs130058','Results')])
        self.assertEqual(sum(float(r['high_p'])<.0001 for r in rows),3)

    def test_figures(self):
        rows=list(plots())
        self.assertEqual(len(rows),54)
        for row, saved in zip(rows,load('aster_correlations'),strict=True):
            self.assertEqual(row['r'],float(saved['r']))
            self.assertEqual(row['p'],float(saved['p']))
            if not row['omitted_pair']:
                self.assertLess(abs(row['r']-float(row['reported_r'])),.01)
        self.assertEqual(sum((r['p']<.05)!=(r['figure']=='5') for r in rows),2)
