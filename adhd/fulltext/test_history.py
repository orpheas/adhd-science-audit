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
        eligible={r['pmid'] for r in read('older_checks') if r['status']=='review'}
        eligible.update(r['pmid'] for r in read('older_coverage') if r['source']=='excluded')
        self.assertTrue(set(notes)<=eligible)
        self.assertTrue(all(bool(r['sha256'])==(r['source'] in ('full text','abstract'))
                            for r in read('older_coverage')))

    def test_thresholds(self):
        from thresholds import crossing,candidates
        self.assertIsNone(crossing('p:z','z = 1.96, p = .02'))
        self.assertIsNone(crossing('p:z','z = 2.8, p = .05'))
        self.assertIsNone(crossing('p:z','z = 1.0, p > .01'))
        self.assertTrue(crossing('p:F','F(1,13) = 2.32, p = .037'))
        self.assertEqual(list(candidates()),[list(r.values()) for r in read('thresholds')])
        self.assertEqual(len({r['pmid'] for r in read('thresholds')}),33)

    def test_notices(self):
        notices={(r['pmid'],r['linked_pmid']) for r in read('linked')
                 if 'retract' in r['relationship'].lower()}
        excluded={r['pmid'] for r in read('older_coverage') if r['source']=='excluded'}
        self.assertEqual(len(notices),4)
        self.assertTrue(all(k in excluded for k,_ in notices))
        sources={r['pmid']:set(r['sources'].split()) for r in read('history')}
        self.assertEqual({(k,n,s) for k,n in notices for s in sources[k]},
                         {(r['pmid'],r['notice'],r['citing_pmc']) for r in read('citation_timing')})

    def test_event_and_pooled_calculations(self):
        from binary import binary, bounds, combined
        rows=read('binary')
        self.assertEqual(len(rows),145)
        def verify(row,values):
            for key,x in zip(['printed','low','high'],values):
                self.assertAlmostEqual(float(row[key]),x,delta=.005)
        for row in rows:
            counts=[int(row[k]) for k in ('events1','n1','events2','n2')]
            verify(row,bounds(row['metric'],*binary(row['metric'],*counts)))
        rows+=read('forest')
        pools=read('pooled')
        self.assertEqual(len(pools),52)
        omissions=read('sensitivity')
        self.assertEqual(len(omissions),130)
        for p in pools:
            parts=[r for r in rows if r['figure']==p['figure']]
            model=p['model'].split()[-1]
            verify(p,combined(p['metric'],parts,model))
            for k in ('n1','n2'):
                self.assertEqual(sum(int(r[k]) for r in parts),int(p[k]))
            tests=[r for r in omissions if r['figure']==p['figure']]
            self.assertEqual(len(tests),len(parts))
            self.assertEqual(sum(int(r['changed']) for r in tests),int(p['changes']))
            for i,t in enumerate(tests):
                self.assertEqual(t['omitted'],parts[i]['study'])
                subset=parts[:i]+parts[i+1:]
                result=combined(p['metric'],subset,model if len(subset)>1 else 'Fixed')
                for k,x in zip(['estimate','low','high'],result):
                    self.assertAlmostEqual(float(t[k]),x,delta=.000001)

    def test_model_comparisons(self):
        from models import compare
        parts=read('forest')+read('binary')
        pools={r['figure']:r for r in read('pooled') if r['metric']!='Peto OR'}
        records=read('models')
        self.assertEqual(set(pools),{r['figure'] for r in records})
        self.assertEqual(len(records),49)
        for record in records:
            fig=record['figure']
            p=pools[fig]
            result=compare(p,[r for r in parts if r['figure']==fig])
            for k,v in result.items():
                self.assertEqual(str(v),record[k])
            self.assertAlmostEqual(result['q'],float(record['printed_q']),delta=.005)
            self.assertAlmostEqual(result['i2'],float(record['printed_i2']),delta=.5)
            model=p['model'].split()[-1].lower()
            for field,key in [('estimate','printed'),('low','low'),('high','high')]:
                self.assertAlmostEqual(result[model+'_'+field],float(p[key]),delta=.005)
        changed={r['figure'] for r in records if r['changed']=='1'}
        self.assertEqual(changed,{'137','153','181','187','196','217'})

    def test_ranked_recalculations(self):
        from check_ranked import sleep_checks, snap_checks
        sleep = list(sleep_checks())
        self.assertEqual(len(sleep), 12)
        self.assertTrue(all(row[-1] for row in sleep))
        _, low, high, _ = next(row for row in sleep if '1.96' in row[0])
        self.assertLess(low, .05)
        self.assertGreater(high, .05)
        snap = list(snap_checks())
        self.assertEqual([round(row[3], 2) for row in snap], [-4.52, -5.62, -3.41])
        self.assertTrue(all(row[-1] < .01 for row in snap))

    def test_citation_ranking(self):
        import json
        from pathlib import Path
        rows=read('impact')
        self.assertEqual(len(rows),10555)
        self.assertEqual({r['pmid'] for r in rows},{r['pmid'] for r in read('history')})
        self.assertEqual(rows,sorted(rows,key=lambda r:(-int(r['citations']),r['pmid'])))
        notes=json.loads(Path(__file__).with_name('impact_notes.json').read_text())
        for key, phrase in {'29363986':'2016 survey', '2387789':'123 hyperactive',
                            '19506906':'candidate-gene', '23360949':'54 trials',
                            '12003449':'46% by parent'}.items():
            self.assertIn(phrase, notes[key])
        self.assertEqual(set(notes),{r['pmid'] for r in rows if int(r['rank'])<=175})
        self.assertEqual(sum(int(r['checks']) for r in rows[:100]),507)
        self.assertEqual(sum(bool(r['notices']) for r in rows[:100]),7)
        self.assertEqual({r['pmid'] for r in rows[:100] if int(r['flags'])},{'28219628'})
        pairs=read('impact_trace')
        self.assertEqual(len({(r['pmid'],r['citing_pmc']) for r in pairs}),401)
        self.assertEqual(sum(bool(r['candidate_paragraphs']) for r in pairs if r['pmid']=='16420712'),34)
