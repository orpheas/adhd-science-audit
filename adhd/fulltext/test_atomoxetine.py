import unittest
from caudate import load
from atomoxetine import DATA, decompose, screen


class AtomoxetineTests(unittest.TestCase):
    def test_change(self):
        for row in load('atomoxetine_gaps'):
            ch = int(row['channel'])
            r = decompose(ch)
            self.assertEqual(row,{k:str(v) for k,v in r.items()})
            self.assertAlmostEqual((r['pre_placebo']+r['pre_drug'])/2,DATA[ch][0])
            self.assertAlmostEqual(r['post_drug']-r['pre_drug']-r['post_placebo']+r['pre_placebo'],
                                   r['change_gap'])
        self.assertGreater(decompose(22)['post_p_floor'],.74)
        self.assertEqual(decompose(10)['post_p_floor'],'')

    def test_screen(self):
        self.assertEqual(load('atomoxetine_screen'),[{k:str(v) for k,v in r.items()} for r in screen()])
        for r in screen():
            self.assertLess(r['two'],.05)
            for key in ('full','full_from_mean_sd'):
                self.assertEqual(r[key]<.05,r['source']=='Results controls')

    def test_trace_pattern(self):
        data = load('atomoxetine_traces')
        self.assertEqual(len(data),10)
        for key in ('axis_reading','recentered'):
            r = {row['condition']:float(row[key]) for row in data if row['channel']=='22'}
            self.assertLess(abs(r['post_drug']-r['post_placebo']),.01)
            self.assertGreater(r['pre_placebo']-r['pre_drug'],.04)
