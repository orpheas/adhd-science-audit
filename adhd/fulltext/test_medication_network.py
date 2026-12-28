import unittest
from medication_network import networks, audit, read
from mta_models import models, checks


class TreatmentTests(unittest.TestCase):
    def test_tables(self):
        groups = networks()
        self.assertEqual(len(groups),9)
        self.assertEqual(sum(map(len,groups.values())),186)
        ranks = read('ranks')
        self.assertEqual(len(ranks),62)
        for name,data in groups.items():
            ok,fit = audit(name,data)
            self.assertTrue(ok,name)
            rows = [r for r in ranks if r['network']==name]
            self.assertEqual(set(fit),{r['drug'] for r in rows})
            for row in rows:
                score,rank = fit[row['drug']]
                self.assertAlmostEqual(score,float(row['sucra']),delta=.81)
                self.assertAlmostEqual(rank,float(row['mean_rank']),delta=.1)

    def test_detect_reversal(self):
        data = networks()['CliniciansAdult']
        key = 'Amphetamines','Methylphenidate'
        y,l,h = data[key]
        data[key] = -y,-h,-l
        self.assertFalse(audit('CliniciansAdult',data)[0])

    def test_mta_rows(self):
        rows = models()
        results = list(checks(rows))
        self.assertEqual(len(results),159)
        self.assertEqual([x[:3] for x in results if not x[-1]],[('1','WIAT Math','group')])
        self.assertEqual([sum(bool(r['reported_effect']) for r in rows if r['table']==t)
                          for t in '23'],[12,19])
        self.assertEqual(sum(t=='1' and term=='interaction' and hi<.025
                             for t,_,term,_,_,hi,_ in results),8)
