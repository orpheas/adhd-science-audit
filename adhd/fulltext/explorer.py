"""Build a self-contained, searchable local inspection report."""
import json
from pathlib import Path
from report import read

papers={r['pmc']:dict(r,tests=[],files=[]) for r in read('sample')}
for name in ['coverage','notices']:
    for r in read(name):
        papers[r['pmc']].update(r)
for r in read('checks'):
    papers[r['pmc']]['tests'].append([r['location'],r['metric'],r['printed'],
        r['estimate_or_recomputed_p'] if r['metric'].startswith('p:') else '',r['status']])
for r in read('odds'):
    papers[r['pmc']]['tests'].append(['table '+r['table']+' row '+r['row'],'exp(B)',
        'B = '+r['coefficient']+', OR = '+r['printed_OR'],r['exp_B'],'compatible' if r['compatible']=='1' else 'review'])
for r in read('asset_checks'):
    papers[r['pmc']]['files'].append(' · '.join([r['kind'],r['file'],r['status']]))
for p in papers.values():
    p['tests'].sort(key=lambda t:t[-1]!='review')
    p['flags']=sum(t[-1]=='review' for t in p['tests'])
payload=json.dumps(list(papers.values()),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
Path('explorer.html').write_text(Path('template.html').read_text().replace('/*DATA*/',payload))
