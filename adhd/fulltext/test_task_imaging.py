import unittest

from caudate import load
from task_imaging import anova, hai


class TaskImaging(unittest.TestCase):
    def test_graph(self):
        points=load('zhu_caps')
        self.assertEqual(len(points),18)
        tests=load('zhu_tests')
        for r in tests[:4]:
            self.assertLess(abs(float(r['reported_F'])-float(r['F_from_table'])),.004)
        self.assertEqual([r['measure'] for r in tests[4:] if float(r['p_from_table'])>.05],
                         ['Ch4','Ch34'])
        for r in tests[4:]:
            group=[p for p in points if p['channel']==r['measure']]
            self.assertEqual([p['group'] for p in group],['TD','PI','C'])
            means=[(1380-(int(p['upper_y'])+int(p['lower_y']))/2)/2500 for p in group]
            widths=[(int(p['lower_y'])-int(p['upper_y']))/5000 for p in group]
            self.assertAlmostEqual(anova(means,widths),float(r['F_from_plot']))
            self.assertLess(float(r['p_from_plot']),.05)

    def test_contrasts(self):
        rows=load('li_changes')
        self.assertEqual(len(rows),3)
        for row in rows:
            a,b,u,v=[float(row[k]) for k in ('TT_change','G_change','TT_t','G_t')]
            self.assertAlmostEqual(abs((a-b)/(a/u-b/v)),float(row['largest_abs_stat']))
            self.assertLess(float(row['largest_abs_stat']),.68)

    def test_sidedness(self):
        for row in hai():
            self.assertEqual(round(row['two_sided_p'],2),row['table_p'])
            self.assertGreater(row['directional_p'],.05)
