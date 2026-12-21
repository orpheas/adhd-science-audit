"""Reconstruct selected published metrics. No patient-level inputs required."""
import csv
from itertools import product
from statistics import mean
from scipy.stats import chi2_contingency
from report import read

def counts(n,percent):
    return [k for k in range(n+1) if abs(100*k-percent*n)<=n/2]

def wang():
    for variable,x,y,reported in [('female',35,56,.005),('Siemens',74,88,.019),('right-handed',83,95,.013)]:
        values=[chi2_contingency([[a,373-a],[b,402-b]],correction=c).pvalue
                for a,b,c in product(counts(373,x),counts(402,y),(False,True))]
        pseudo=chi2_contingency([[x,100-x],[y,100-y]],correction=True).pvalue
        yield dict(variable=variable,adhd_percent=x,control_percent=y,reported=reported,
                   minimum=min(values),maximum=max(values),percent_as_count=pseudo)

def alves():
    # Figure 2, actual rows TD, ADHD, ASD. Compare diagonal and row totals with Table 4.
    for model,diag,totals,reported in [
        ('LSTM',[59,60,57],[60]*3,.978),('CNN',[55,68,46],[62,68,50],.920),
        ('LR',[55,52,60],[60]*3,.928),('SVM',[55,52,60],[60]*3,.928),
        ('MLP',[51,52,60],[60]*3,.905),('NB',[42,43,60],[60]*3,.805)]:
        yield dict(model=model,correct=sum(diag),total=sum(totals),reported=reported,
                   reconstructed=sum(diag)/sum(totals),macro_recall=mean(a/b for a,b in zip(diag,totals)))

def sun(npos,nneg):
    return [(tp,tn) for tp,tn in product(range(npos+1),range(nneg+1))
            if round(100*tp/npos,1)==82.1 and round(100*tn/nneg,1)==87.5
            and round(100*(tp+tn)/(npos+nneg),1)==85.3]

def overlap():
    # Fractional scoring scenario, equal fold weights, using original supplement.
    rows=read('imaging_folds')
    for table,target in [('S2',95.34),('S3',97.23),('S4',98.18),('S5',99.05)]:
        subset=[r for r in rows if r['table']==table]
        share=mean(int(r['overlap'])/int(r['first']) for r in subset)
        yield dict(table=table,reported=target,mean_overlap_pct=round(100*share,3),
                   required_elsewhere_pct=round((target-100*share)/(1-share),3))

if __name__=='__main__':
    print('ADHD positive',sun(40,28),'controls positive',sun(28,40))
    for fn in (wang,alves,overlap):
        rows=list(fn())
        with open('metrics_'+fn.__name__+'.csv','w') as stream:
            out=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
            out.writeheader()
            out.writerows(rows)
