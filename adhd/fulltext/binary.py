"""Reconstruct binary trial contrasts and complete multi-study totals."""
from forest import N, Z, effect, Path, re, sys, csv, sqrt
from reproduce import pool
from math import exp, log
from report import read

END=r'\d+(?:\.\d+)?% '+N+r' \['+N+', '+N+r'\]'
ROW=re.compile(r'(.+?\b((?:19|20)\d\d)[a-z]?) '+r'(\d+) '*4+END)
TOTAL=re.compile(r'Total \(95% CI\) (\d+) (\d+) '+END)

def binary(metric,a,n,b,m):
    assert 0<=a<=n and 0<=b<=m and min(n,m)>0
    if metric=='Peto OR':
        total=n+m
        events=a+b
        v=n*m*events*(total-events)/(total**2*(total-1))
        return (a-n*events/total)/v,1/v
    if metric=='RD':
        diff=a/n-b/m
        if min(a,n-a,b,m-b)==0:
            a,n,b,m=a+.5,n+1,b+.5,m+1
        return diff,a*(n-a)/n**3+b*(m-b)/m**3
    if metric!='RR':
        raise ValueError(metric)
    if min(a,b)==0:
        a,n,b,m=a+.5,n+1,b+.5,m+1
    return log((a/n)/(b/m)),1/a-1/n+1/b-1/m

def bounds(metric,x,v):
    delta=Z*sqrt(v)
    xs=[x,x-delta,x+delta]
    return list(map(exp,xs)) if metric in ('RR','Peto OR') else xs

def checked(row,values):
    gap=max(abs(x-float(row[k])) for x,k in zip(values,['printed','low','high']))
    return dict(row,calc=round(values[0],6),calc_low=round(values[1],6),
                calc_high=round(values[2],6),max_gap=round(gap,8))

def combined(metric,rows,model):
    if metric in ('MD','SMD'):
        pairs=[effect(tuple(float(r[k]) for k in 'mean1 sd1 n1 mean2 sd2 n2'.split()),metric=='SMD') for r in rows]
    else:
        counts=[tuple(int(r[k]) for k in 'events1 n1 events2 n2'.split()) for r in rows]
        pairs=[binary(metric,*c) for c in counts]
    x,_,_,q=pool(pairs)
    w=sum(1/v for _,v in pairs)
    if metric=='RR':
        top=sum(a*m/(n+m) for a,n,b,m in counts)
        bottom=sum(b*n/(n+m) for a,n,b,m in counts)
        x=log(top/bottom)
        q=sum((y-x)**2/v for y,v in pairs)
        if model=='Fixed':
            v=sum((n*m*(a+b)-a*b*(n+m))/(n+m)**2 for a,n,b,m in counts)/(top*bottom)
            return bounds(metric,x,v)
    if metric=='RD':
        return None
    if model=='Random':
        tau=max(0,(q-len(rows)+1)/(w-sum(1/v**2 for _,v in pairs)/w))
        pairs=[(y,v+tau) for y,v in pairs]
        x=pool(pairs)[0]
        w=sum(1/v for _,v in pairs)
    return bounds(metric,x,1/w)

def build(text):
    trials=[]
    pooled=[]
    sensitivity=[]
    continuous=read('forest')
    for page,block in enumerate(text.split('\f'),1):
        if not 529<=page<=594:
            continue
        for fig,body in re.findall(r'Figure (\d+):([\s\S]+?)(?=Figure \d+:|\Z)',block):
            model=re.search(r'(IV|Peto|M-H), (Fixed|Random), 95% CI',body)
            if not model:
                continue
            lines=[' '.join(l.split()) for l in body.splitlines()]
            rows=[r for r in continuous if r['figure']==fig and int(r['page'])==page]
            heading=body.split('Study or Subgroup')[0].strip().splitlines()
            for name,metric in [('Peto Odds Ratio','Peto OR'),('Risk Ratio','RR'),('Risk Difference','RD')]:
                header=' '.join(heading[-1].split())
                if name not in header:
                    continue
                arms=header.split(name)[0].strip().replace('Methyphenidate','Methylphenidate')
                title=' '.join(' '.join(heading[:-1]).split())
                for line in lines:
                    match=ROW.fullmatch(line)
                    if match:
                        r=dict(zip('study year events1 n1 events2 n2 printed low high'.split(),match.groups()))
                        r.update(page=page,figure=fig,caption=title,arms=arms,metric=metric)
                        values=bounds(metric,*binary(metric,*map(int,match.groups()[2:6])))
                        rows.append(checked(r,values))
                        trials.append(rows[-1])
            totals=[TOTAL.fullmatch(l) for l in lines if TOTAL.fullmatch(l)]
            if len(totals)!=1 or len(rows)<2:
                continue
            n,m,x,lo,hi=totals[0].groups()
            if any(sum(int(r[k]) for r in rows)!=int(t) for k,t in [('n1',n),('n2',m)]):
                continue
            r=rows[0]
            vals=combined(r['metric'],rows,model[2])
            if vals:
                null=1 if r['metric'] in ('RR','Peto OR') else 0
                def direction(interval):
                    return int(interval[1]>null)-int(interval[2]<null)
                changes=0
                for i,removed in enumerate(rows):
                    subset=rows[:i]+rows[i+1:]
                    result=(combined(r['metric'],subset,model[2]) if len(subset)>1 else
                            [float(subset[0][k]) for k in ('calc','calc_low','calc_high')])
                    changed=direction(result)!=direction(vals)
                    changes+=int(changed)
                    sensitivity.append(dict(figure=fig,omitted=removed['study'],position=i+1,
                        estimate=round(result[0],6),low=round(result[1],6),high=round(result[2],6),changed=int(changed)))
                base={k:r[k] for k in ('page','figure','caption','arms','metric')}
                pooled.append(checked(dict(base,study='Pooled · '+str(len(rows))+' rows',year=min(t['year'] for t in rows),years=' '.join(sorted(set(t['year'] for t in rows))),changes=changes,
                    model=' '.join(model.groups()),n1=n,n2=m,printed=x,low=lo,high=hi),vals))
    for name,data in [('binary',trials),('pooled',pooled),('sensitivity',sensitivity)]:
        with open(name+'.csv','w') as stream:
            out=csv.DictWriter(stream,fieldnames=data[0].keys(),lineterminator='\n')
            out.writeheader()
            out.writerows(data)

if __name__=='__main__':
    build(Path(sys.argv[1]).read_text())
