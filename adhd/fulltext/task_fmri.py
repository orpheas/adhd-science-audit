"""Recalculate selected task fMRI statistics transcribed from PMC."""
from math import sqrt
from scipy.stats import f, t, ttest_ind_from_stats

def corr_p(r,n):
    return 2*t.sf(abs(r)*sqrt((n-2)/(1-r*r)),n-2)

def critical_r(n):
    q = t.isf(.025,n-2)
    return q/sqrt(q*q+n-2)

# Fassbender Table 2, control and ADHD means and spreads, printed |t|
BEHAVIOR = {'MST omissions':(.53,.22,1.32,.40,1.71),
            'AT omissions':(.67,.36,2.70,.85,2.21),
            'VSAT omissions':(1.24,.77,5.89,1.81,2.29),
            'AT latency':(1027.74,273.94,1027.74,424.74,.73)}

def behavior_test(row,sem=False):
    a,b,c,d,_ = row
    if sem:
        b,d = b*sqrt(13),d*sqrt(12)
    return ttest_ind_from_stats(a,b,13,c,d,12)

def peterson():
    # Table 1, missing observations accounted for in social position and IQ.
    for a,s,n,b,d,m,stat in [(14.1,2.5,16,13.4,3.1,20,.45),
                             (39.8,13,14,50,12.9,19,5.46),
                             (101.2,18.6,16,118.5,13,19,10.46)]:
        yield stat,ttest_ind_from_stats(a,s,n,b,d,m).statistic**2, f.sf(stat,1,n+m-2)

if __name__ == '__main__':
    for name,row in BEHAVIOR.items():
        print(name,'published',row[-1], 'SD',behavior_test(row),'SEM',behavior_test(row,True))
    print('Fassbender correlations',corr_p(.53,25),corr_p(.73,12))
    print('Brotman left amygdala',f.sf(4.53,3,122))
    for value in (8.904,6.904,6.713,6.507,4.561,1.03):
        print('Liddle',value,f.sf(value,1,17))
    print('Peterson printed, reconstructed F, implied p',list(peterson()))
    print('Rubia r threshold',critical_r(12),'p at .4',corr_p(.4,12))
    for r in (-.74,.55,-.79,.42,-.67):
        print('Suskauer',r,corr_p(r,25))
    for value in (6.5,3.1):
        print('Posner',value,f.sf(value,1,27))
