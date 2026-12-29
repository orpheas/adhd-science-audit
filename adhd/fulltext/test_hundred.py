from collections import Counter
import unittest
from hundred import generate, reviews, ROOT, read
from hundred_checks import calculations


class HundredReviewTests(unittest.TestCase):
    def test_scope_and_links(self):
        rows=read('hundred_sources')
        self.assertEqual(len(rows),100)
        self.assertEqual(Counter(x['scope'] for x in rows),
                         {'Full text':43,'Abstract':56,'Citation trail only':1})
        self.assertEqual((ROOT/'TOP_100.md').read_text(),generate())
        self.assertEqual(len(reviews()),38)
        for key,d in reviews().items():
            self.assertTrue(all(1<=n<=100 and rows[n-1]['pmid']!=key for n in d['related']))
            self.assertTrue(d['paragraphs']>0)
            self.assertEqual(d['scope'],'Full text')

    def test_traces(self):
        rows=read('hundred_trace')
        self.assertEqual(len(rows),5565)
        self.assertEqual(len(set(x['citing_pmc'] for x in rows)),1457)
        self.assertEqual(len(set((x['rank'],x['citing_pmc'],x['paragraph']) for x in rows)),len(rows))
        self.assertEqual({x['rank']:x['pmid'] for x in rows},
                         {x['rank']:x['pmid'] for x in read('impact')[:100]})

    def test_aggregate(self):
        self.assertEqual(read('hundred_checks'),[{k:str(v) for k,v in x.items()} for x in calculations()])
        cells=read('hundred_mri')
        self.assertEqual(len(cells),24)
        self.assertEqual([sum(x[k]=='True' for x in cells) for k in
                          ['missing_decimal','reversed','nominal_conflict']],[9,3,4])
        self.assertEqual([r['value'] for r in calculations() if r['rank']==83],[29,17,9,4])


class AccessQueueTests(unittest.TestCase):
    def test_outstanding_originals(self):
        from fulltext_scope import FULL
        waiting = read('pending_fulltexts')
        self.assertEqual([(r['rank'],r['pmid']) for r in waiting],
                         [(r['rank'],r['pmid']) for r in read('hundred_sources') if r['rank'] not in FULL])
        self.assertTrue(all(r['publisher']=='https://doi.org/'+r['doi'] for r in waiting))
