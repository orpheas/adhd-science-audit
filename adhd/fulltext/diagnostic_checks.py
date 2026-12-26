"""Reconcile ADHD performance metrics from published tables and text."""
import math
from xml.etree import ElementTree as ET
from scipy.stats import binomtest
from caudate import ROOT, write


def table(pmc, label):
    path = ROOT/f'cache/PMC{pmc}/PMC{pmc}.1.xml'
    tab = ET.parse(path).find(f".//table-wrap[@id='{label}']")
    return [[' '.join(''.join(i.itertext()).split()) for i in tr] for tr in tab.iter('tr')]


def metrics(paper, model, cases, controls, tp, tn):
    fn, fp = cases-tp, controls-tn
    sens, spec = tp/cases, tn/controls
    return dict(paper=paper, model=model, cases=cases, controls=controls,
                tp=tp, fn=fn, tn=tn, fp=fp,
                accuracy=(tp+tn)/(cases+controls), balanced=(sens+spec)/2,
                sensitivity=sens, specificity=spec,
                ppv=tp/(tp+fp) if tp+fp else '', npv=tn/(tn+fn) if tn+fn else '')


def reconstruct(paper, model, cases, controls, sensitivity, specificity, tol):
    # Enumerate independently under one prediction per person.
    def unique(n, rate):
        k, = [v for v in range(n+1) if abs(v/n-rate)<=tol]
        return k
    return metrics(paper,model,cases,controls,unique(cases,sensitivity),unique(controls,specificity))


def comparisons():
    yield reconstruct('Lim','healthy',29,29,.759,.828,.0005)
    yield reconstruct('Lim','healthy + ASD',29,48,.793,.750,.0005)
    yield reconstruct('Lim','ASD',29,19,.862,.842,.0005)
    yield reconstruct('Sen','holdout',77,94,.4545,.8510,.0001)
    yield reconstruct('Wiebe','76 features',18,18,.56,.83,.005)
    yield reconstruct('Wiebe','11 features',18,18,.78,.83,.005)
    raw = table(9214968,'Tab1')
    for col,name in [(1,'WeDA'),(3,'SNAP-IV')]:
        tp,fn = map(int,raw[2][col:col+2])
        fp,tn = map(int,raw[3][col:col+2])
        yield metrics('Luo',name,tp+fn,tn+fp,tp,tn)


def sites():
    sizes = table(3499771,'T1')[-7:-1]
    scores = table(3499771,'T4')
    for i,model in enumerate(['degree masked','degree unmasked','3-cycle masked','3-cycle unmasked']):
        rows = []
        col = 1+3*i
        for site,score in zip(sizes,scores[2:-1],strict=True):
            n,controls = int(site[1]),int(site[5])
            acc,spec,sens = map(float,score[col:col+3])
            row = reconstruct('Dey',model,n-controls,controls,sens,spec,.00011)
            rows.append(row)
            yield dict(site=score[0],printed_pct=acc,**row)
        args = [sum(r[key] for r in rows) for key in ('cases','controls','tp','tn')]
        yield dict(site='pooled',printed_pct=float(scores[-1][col]),**metrics('Dey',model,*args))


def repeated():
    for label in ('T2','T3'):
        for row in table(5596085,label)[1:]:
            a,b,c,d = [float(row[i].split()[0]) for i in (1,2,3,5)]
            def feasible(n,p):
                return [k for k in range(n+1) if abs(100*k/n-p)<=.05000001]
            fits = [(x,y) for x in feasible(117*20,a) for y in feasible(98*20,b)
                    if abs(100*(x+y)/(215*20)-c)<=.05000001 and
                    abs(50*(x/(117*20)+y/(98*20))-d)<=.05000001]
            yield dict(table=label,features=row[0],sensitivity=a,specificity=b,
                       accuracy=c,balanced=d,compatible_pairs=len(fits))


def paired():
    a,b = list(comparisons())[-2:]
    for key in ('tp','tn'):
        x,y = a[key],b[key]
        for common in range(x+y-55,min(x,y)+1):
            yield dict(metric='sensitivity' if key=='tp' else 'specificity',
                       both_correct=common,wearable_only=x-common,scale_only=y-common,
                       exact_p=binomtest(y-common,x+y-2*common).pvalue)


def lim_figure():
    # Manual center x readings in the 756 x 608 PMC Figure 1 JPEG, top to bottom.
    # Row order here is display order, not participant identifiers.
    case = [501,460,462,None,712,470,643,370,677,369,432,589,564,645,588,
            574,634,364,677,626,597,614,286,681,604,424,567,263,304]
    control = [331,375,129,415,370,200,230,645,290,415,586,427,177,160,
               246,156,406,515,375,175,317,618,435,317,304,401,147,179,374]
    for i,(a,b) in enumerate(zip(case,control,strict=True),1):
        yield dict(display_row=i,adhd_x=a,control_x=b)


def intervals():
    for r in comparisons():
        if r['paper']!='Wiebe':
            continue
        for metric,n,k in [('accuracy',36,r['tp']+r['tn']),('sensitivity',18,r['tp']),
                           ('specificity',18,r['tn'])]:
            p = k/n
            ci = binomtest(k,n).proportion_ci(method='wilson')
            # Compare a common denominator of 36 with the printed, rounded point estimates.
            center = round(p,2)
            delta = round(1.96*math.sqrt(center*(1-center)/36),2)
            yield dict(model=r['model'],metric=metric,correct=k,n=n,estimate=p,
                       wilson_low=ci.low,wilson_high=ci.high,
                       wald36_low=round(center-delta,2),wald36_high=round(center+delta,2))


if __name__=='__main__':
    for name,fn in [('lim_figure',lim_figure),('models',comparisons),('sites',sites),('repeated',repeated),
                    ('paired',paired),('intervals',intervals)]:
        write('diagnostic_'+name+'.csv',fn())
