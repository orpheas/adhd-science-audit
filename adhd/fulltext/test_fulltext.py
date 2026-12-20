import unittest
from audit import ET,checks
from odds import compare
from report import read


class FullTextTest(unittest.TestCase):
    def test_isolation(self):
        article=ET.fromstring("""<article><body>
        <p>HR 0.51, 95% CI 0.42–0.41</p>
        <table-wrap><table><tr><th>OR (95% CI)</th></tr>
        <tr><td>2.24 (2.12–1.38)</td></tr></table></table-wrap>
        <fig><caption><p>HR 1.6, 95% CI 0.1–0.2</p></caption></fig>
        </body></article>""")
        results=list(checks(article))
        self.assertEqual(len(results),2)
        self.assertTrue(all(x[-1]=='review' for x in results))

    def test_odds_rounding(self):
        self.assertTrue(compare('1.374','3.953'))
        self.assertFalse(compare('0.646','2.928'))

    def test_ledgers(self):
        papers=read('coverage')
        self.assertEqual(len({r['pmc'] for r in papers}),2280)
        included={r['pmc'] for r in papers if r['status']=='ok'}
        self.assertEqual(len(included),1926)
        self.assertNotIn('PMC7093768',included)
        for name in ('checks','odds','assets','asset_checks'):
            self.assertTrue({r['pmc'] for r in read(name)}<=included)
        self.assertEqual(sum(int(r['checks'] or 0) for r in papers),len(read('checks')))
        self.assertEqual(sum(int(r['selected']) for r in read('assets')),len(read('asset_checks')))
