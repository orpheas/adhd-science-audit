"""Compare fixed and random effects and verify NICE heterogeneity statistics."""
import csv
import re
import sys
from pathlib import Path
from math import log
from binary import combined, binary, effect, read

def compare(p,rows):
    metric=p['metric']
    if metric=='Peto OR':
        return None
    fixed=combined(metric,rows,'Fixed')
    random=combined(metric,rows,'Random')
    if metric=='RR':
        pairs=[binary(metric,*[int(r[k]) for k in ('events1','n1','events2','n2')]) for r in rows]
        centre=log(fixed[0])
    else:
        pairs=[effect(tuple(float(r[k]) for k in 'mean1 sd1 n1 mean2 sd2 n2'.split()),metric=='SMD') for r in rows]
        centre=fixed[0]
    q=sum((x-centre)**2/v for x,v in pairs)
    df=len(rows)-1
    i2=100*max(0,1-df/q) if q else 0
    null=int(metric=='RR')
    result=dict(figure=p['figure'],metric=metric,original=p['model'],rows=len(rows),
                q=round(q,7),i2=round(i2,4))
    for label,values in [('fixed',fixed),('random',random)]:
        for name,value in zip(('estimate','low','high'),values):
            result[label+'_'+name]=round(value,7)
        result[label+'_includes_null']=int(values[1]<=null<=values[2])
    result['changed']=int(result['fixed_includes_null']!=result['random_includes_null'])
    return result

def build(text):
    pages=text.split('\f')
    trials=read('forest')+read('binary')
    results=[]
    for p in read('pooled'):
        fig=p['figure']
        r=compare(p,[t for t in trials if t['figure']==fig])
        if r is None:
            continue
        block=pages[int(p['page'])-1].split('Figure '+fig+':')[1].split('Figure ')[0]
        matches=re.findall(r'Chi² = ([\d.]+), df = (\d+).*?I² = (\d+)%',' '.join(block.split()))
        if len(matches)!=1 or int(matches[0][1])!=r['rows']-1:
            raise ValueError((fig,matches))
        r['printed_q'],_,r['printed_i2']=matches[0]
        results.append(r)
    with open('models.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=results[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(results)

if __name__=='__main__':
    build(Path(sys.argv[1]).read_text())
