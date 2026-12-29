import unittest
from top_cited import calculations, load, loci


class TopCited(unittest.TestCase):
    def test_tables(self):
        rows=sorted(calculations(),key=lambda x:x['rank'])
        self.assertEqual(load('top_cited_checks'),[{k:str(v) for k,v in x.items()} for x in rows])
        actual={x['check']:x['value'] for x in rows}
        self.assertEqual(actual['Total scans'],824)
        self.assertEqual({r['rank'] for r in rows},{3,11,13,14})
        self.assertAlmostEqual(actual['Geography LRT 13.01 with df=6'],.0429,places=4)
        self.assertAlmostEqual(actual['Weighted approximation if lowest stratum=0%'],4.2163)

    def test_frozen_sources(self):
        variants=load('top_cited_loci')
        self.assertEqual(len(variants),12)
        self.assertTrue(all(float(r['p'])<5e-8 for r in variants))


class PrevalenceTrend(unittest.TestCase):
    def test_figure_readings(self):
        from prevalence_trend import CENTERS, BINS, trend, overlap_range
        self.assertEqual(len(CENTERS),28)
        self.assertEqual(sum(k for _,_,k in BINS),135)
        self.assertEqual([sum(map(len,CENTERS[a:b])) for a,b,_ in BINS],[7,13,32,34,28,14])
        self.assertEqual([round(trend(i),3) for i in (-2,0,2)],[-.173,.080,.333])
        self.assertEqual([round(v,3) for v in overlap_range()],[-.498,.693])
