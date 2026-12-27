import unittest
from top_cited import calculations, load, trace_regions, loci


class TopCited(unittest.TestCase):
    def test_tables(self):
        rows=sorted(calculations(),key=lambda x:x['rank'])
        self.assertEqual(load('top_cited_checks'),[{k:str(v) for k,v in x.items()} for x in rows])
        actual={x['check']:x['value'] for x in rows}
        self.assertEqual(actual['Total scans'],824)
        self.assertAlmostEqual(actual['full DSM-IV PPV'],21.4,places=1)
        self.assertAlmostEqual(actual['Geography LRT 13.01 with df=6'],.0429,places=4)
        self.assertAlmostEqual(actual['Weighted approximation if lowest stratum=0%'],4.2163)

    def test_frozen_sources(self):
        variants=load('top_cited_loci')
        self.assertEqual(len(variants),12)
        self.assertTrue(all(float(r['p'])<5e-8 for r in variants))
        traces=load('top_cited_regions')
        self.assertEqual(len({r['citing_pmc'] for r in traces}),11)
        self.assertEqual(sum(r['left_sensorimotor']=='decrease' for r in traces),1)
