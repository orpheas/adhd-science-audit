import unittest
from scipy.stats import t
from caudate import load
from space_check import convert, select
from cross_inputs import project
import numpy as np


class InputReview(unittest.TestCase):
    def test_counts(self):
        rows = load('sdm_counts')
        self.assertEqual(len(rows),42)
        self.assertEqual([r['study'] for r in rows if r['file_up']!=r['table_up']
                          or r['file_down']!=r['table_down']],['Eckert'])
        for group,expected in [('ADHD',[152,152]),('Dyslexia',[98,97])]:
            self.assertEqual([sum(int(r[src+'_up'])+int(r[src+'_down']) for r in rows
                                  if r['group']==group) for src in ['table','file']],expected)

    def test_magnitudes(self):
        rows = load('sdm_values')
        self.assertEqual(len(rows),19)
        for r in rows:
            expected = t.isf(float(r['p'].strip('<')),int(r['assumed_df']))
            self.assertLess(abs(expected-abs(float(r['archive_t']))),.006)
        bold = [(float(r['x']),float(r['y']),float(r['z'])) for r in rows
                if r['study']=='Lim' and r['corrected']=='True']
        self.assertEqual(bold,next(p for name,n,p,v in select(7,strict=True) if name.startswith('Lim')))

    def test_conversion(self):
        rows = load('space_points')
        self.assertEqual(len(rows),18)
        for row in rows:
            xyz = [float(row[k]) for k in 'xyz']
            projected = convert(xyz)
            np.testing.assert_allclose(project('', 'spm_tal',projected)[1],xyz,atol=1e-8)
            self.assertAlmostEqual(np.linalg.norm(np.array(projected)-xyz),float(row['mm']),places=3)

    def test_maps(self):
        maps = load('space_maps')
        self.assertEqual(len(maps),104)
        for f,name,n in [('6','original',11),('6','all three',10),('7','original',6),
                         ('7','Lim',6),('7','two only',8),('7','Lim two only',8)]:
            self.assertEqual(sum(int(r['largest_within_2mm'])>=7 for r in maps
                                 if r['file']==f and r['scenario']==name),n)
        pairs = load('space_overlap')
        self.assertEqual(len(pairs),22)
        for r in pairs:
            self.assertEqual(int(r['at_peak']),14 if r['p']=='0.005' else 0)
            self.assertEqual(int(r['clusters_ge7']),int(r['p']=='0.005'))
