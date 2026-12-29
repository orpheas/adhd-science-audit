import unittest
from citation_review import ROOT, reviewed, report, rows


class CitationReview(unittest.TestCase):
    def test_trace(self):
        data=reviewed()
        self.assertEqual(len(data),51)
        self.assertEqual(len({x['citing_pmc'] for x in data.values()}),46)
        self.assertTrue(all(r['scope']=='Full text' for r in data.values()))
        trace={(x['pmid'], x['citing_pmc'], x['paragraph'],ref)
               for x in rows('hundred_trace') for ref in x['refs'].split()}
        for key,x in data.items():
            self.assertIn((key,x['citing_pmc'],x['paragraph'],x['rid']),trace)
        self.assertEqual([int(x['rank']) for x in data.values() if x['label']=='Citation mismatch'],
                         [14,17,18,46,83])
        self.assertEqual((ROOT/'CITATION_REVIEW.md').read_text(),report())
