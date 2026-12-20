import unittest
from history import citations, ET
from forest import recompute
from report import read


class HistoryTests(unittest.TestCase):
    def test_historical_vocabulary(self):
        xml=ET.fromstring("""<article><ref-list><ref><year>1976</year>
        <article-title>The hyperkinetic syndrome</article-title>
        <pub-id pub-id-type="pmid">123</pub-id></ref></ref-list></article>""")
        self.assertEqual(next(citations(xml))[:2],('123','1976'))
        xml.find('.//year').text='2020'
        self.assertFalse(list(citations(xml)))

    def test_provenance(self):
        papers=read('history')
        self.assertEqual(len({p['pmid'] for p in papers}),len(papers))
        sources={p['pmc'] for p in read('coverage') if p['status']=='ok'}
        for row in papers:
            ids=set(row['sources'].split())
            self.assertEqual(int(row['citing_papers']),len(ids))
            self.assertTrue(ids<=sources)

    def test_forest(self):
        rows=read('forest')
        self.assertEqual(len(rows),263)
        for row in rows:
            inputs=[row[k] for k in ('mean1','sd1','n1','mean2','sd2','n2')]
            result=recompute(row['metric'],inputs)
            for column,x in zip(['printed','low','high'],result):
                self.assertAlmostEqual(float(row[column]),x,delta=.005)

    def test_screens(self):
        from collections import Counter
        index={r['pmid']:r for r in read('history')}
        coverage=read('older_coverage')
        counts=Counter(r['pmid'] for r in read('older_checks'))
        self.assertEqual(len(coverage),len(index))
        self.assertEqual({r['pmid'] for r in coverage},set(index))
        for row in coverage:
            self.assertIn(row['pmid'],index)
            self.assertEqual(int(row['count']),counts[row['pmid']])
            if row['source']=='excluded':
                self.assertEqual(int(row['count']),0)

    def test_reference_checks(self):
        from references import compare
        base=dict(title='ADHD in adults',year='2000')
        self.assertFalse(compare(base,'2001','ADHD IN ADULTS.'))
        self.assertIn('year',compare(base,'1998',base['title']))
        self.assertIn('title',compare(base,'2000','ADHD treatment trials'))
        index={r['pmid']:r for r in read('history')}
        for r in read('reference_flags'):
            base=index[r['pmid']]
            self.assertIn(r['pmc'],base['sources'].split())
            self.assertEqual(r['reason'],compare(base,r['year'],r['title']))

    def test_review_notes(self):
        import json
        from pathlib import Path
        notes=json.loads(Path(__file__).with_name('context.json').read_text())
        self.assertEqual(set(notes),{r['pmid'] for r in read('older_checks') if r['status']=='review'})
