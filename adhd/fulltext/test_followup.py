import unittest
from report import read
from scatter_check import ADHD,CONTROLS,CHANGE_ADHD,CHANGE_CONTROLS,estimate,sensitivity


class Followup(unittest.TestCase):
    def test_scatter(self):
        for a,b,r,s in [(ADHD,CONTROLS,.53,.73),(CHANGE_ADHD,CHANGE_CONTROLS,.52,.59)]:
            self.assertEqual((len(a),len(b)),(12,13))
            self.assertLess(abs(estimate(a+b)-r),.01)
            self.assertLess(abs(estimate(a)-s),.01)
        self.assertLess(sensitivity(ADHD,CONTROLS)[1],.011)
        self.assertGreater(sensitivity(CHANGE_ADHD,CHANGE_CONTROLS)[1],.30)

    def test_files(self):
        prior={(r['pmc'],r['file']):r['sha256'] for r in read('imaging_sources') if r['sha256']}
        rows=read('followup_sources')
        self.assertEqual(len({(r['pmc'],r['file']) for r in rows}),138)
        self.assertEqual(len({r['pmc'] for r in rows}),34)
        for r in rows:
            self.assertEqual(len(r['sha256']),64)
            if r['prior']=='1':
                self.assertEqual(prior[r['pmc'],r['file']],r['sha256'])
        self.assertEqual(sum(r['prior']=='0' for r in rows),94)

    def test_decisions(self):
        rows=[r for r in read('imaging_sources') if r['sha256']]
        rows.extend(r for r in read('followup_sources') if r['prior']=='0')
        self.assertEqual(len(rows),569)
        self.assertEqual(len(set(r['pmc'] for r in rows)),162)
        hits=read('followup_hits')
        notes=read('followup_review')
        self.assertEqual([int(r['index']) for r in notes],list(range(len(hits))))
        self.assertEqual(len(hits),53)
        cross=[i for i,h in enumerate(hits)
               if rows[int(h['left'])]['pmc']!=rows[int(h['right'])]['pmc']]
        self.assertEqual(cross,[8,18])
        for i in cross:
            self.assertEqual({rows[int(hits[i][k])]['pmc'] for k in ('left','right')},
                             {'PMC3139835','PMC2453122'})
