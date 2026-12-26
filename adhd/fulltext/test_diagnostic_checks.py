import unittest
from caudate import load
from diagnostic_checks import reconstruct, lim_figure


class DiagnosticChecks(unittest.TestCase):
    def test_sites(self):
        rows = load('diagnostic_sites')
        self.assertEqual(len(rows),28)
        for total in (r for r in rows if r['site']=='pooled'):
            sites = [r for r in rows if r['site']!='pooled' and r['model']==total['model']]
            self.assertEqual(len(sites),6)
            for k in ('tp','tn','fp','fn'):
                self.assertEqual(int(total[k]),sum(int(r[k]) for r in sites))
            for r in sites:
                self.assertLess(abs(float(r['printed_pct'])-100*float(r['accuracy'])),.01)
        best = max((r for r in rows if r['site']=='pooled'),key=lambda r:float(r['accuracy']))
        self.assertEqual((best['tp'],best['fn'],best['tn']),('38','40','81'))

    def test_lim(self):
        row = reconstruct('Lim','healthy',29,29,.759,.828,.0005)
        self.assertEqual([round(100*row[k],1) for k in ('accuracy','ppv','npv')],[79.3,81.5,77.4])
        self.assertEqual(sum(r['adhd_x'] is not None and r['adhd_x']<427 for r in lim_figure()),7)
        self.assertEqual(sum(r['control_x']>427 for r in lim_figure()),5)

    def test_models(self):
        rows = load('diagnostic_models')
        self.assertEqual(len(rows),8)
        for r in rows:
            self.assertEqual(int(r['tp'])+int(r['fn']),int(r['cases']))
            self.assertEqual(int(r['tn'])+int(r['fp']),int(r['controls']))
        sen = next(r for r in rows if r['paper']=='Sen')
        self.assertEqual((sen['tp'],sen['fn'],sen['tn']),('35','42','80'))

    def test_intervals(self):
        rows = load('diagnostic_intervals')
        self.assertEqual([(float(r['wald36_low']),float(r['wald36_high'])) for r in rows],
                         [(.54,.84),(.40,.72),(.71,.95),(.68,.94),(.64,.92),(.71,.95)])
        for r in rows:
            self.assertEqual(int(r['n']),36 if r['metric']=='accuracy' else 18)

    def test_pairs_and_repeats(self):
        paired = load('diagnostic_paired')
        self.assertEqual(len(paired),6)
        for name,p in [('sensitivity',.021),('specificity',.002)]:
            values = [float(r['exact_p']) for r in paired if r['metric']==name]
            self.assertLess(max(values),.05)
            self.assertIn(p,[round(v,3) for v in values])
        rows = load('diagnostic_repeated')
        self.assertEqual(len(rows),19)
        self.assertTrue(all(int(r['compatible_pairs'])>0 for r in rows))
