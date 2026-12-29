import csv
from pathlib import Path
import unittest


def rows(name):
    with Path(__file__).with_name(name+'.csv').open() as f:
        return list(csv.DictReader(f))


class SurveyReplication(unittest.TestCase):
    def test_denominators(self):
        a,b,c,d,e,f=rows('nsch2011')[:6]
        self.assertEqual([int(x['n']) for x in (a,b,c)],[76015,75840,76003])
        self.assertEqual(int(a['events'])-int(e['n']),175)
        self.assertEqual([round(float(x['percent']),1) for x in (a,b,c,e,f)],
                         [11,8.8,6.1,82.3,69])
        self.assertAlmostEqual(float(d['percent'])*float(e['percent'])/100,float(b['percent']),5)

    def test_comparisons(self):
        data=rows('nsch2016')
        original=[x for x in data if x['unit']=='ratio' and x['release']=='original']
        published=rows('nsch2016_published')
        self.assertEqual(len(original),32)
        for a,b in zip(original,published,strict=True):
            self.assertEqual(a['measure'],b['measure'])
            for col in ('ratio','lower95','upper95'):
                self.assertEqual(round(float(a['estimate' if col=='ratio' else col]),2),float(b[col]))
        def crossings(release):
            return {x['measure'] for x in data if x['release']==release and x['unit']=='ratio'
                    and float(x['lower95'])<=1<=float(x['upper95'])}
        self.assertEqual(crossings('original')^crossings('revised'),
                         {'Other vs White behavior','Other vs White current'})

    def test_treatment(self):
        for release in ['original','revised']:
            data={x['measure']:x for x in rows('nsch2016') if x['release']==release}
            cells=[data[x] for x in ('both','medication alone','behavior alone','neither')]
            self.assertEqual(sum(int(x['events_or_reference_n']) for x in cells),4222)
            self.assertAlmostEqual(sum(float(x['estimate']) for x in cells),100,5)
            self.assertEqual(int(data['current']['domain_n']),45736)
            self.assertEqual(int(data['current']['events_or_reference_n']),4259)
