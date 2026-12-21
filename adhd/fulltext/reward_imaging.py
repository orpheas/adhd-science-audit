"""Recalculate selected published PET and fMRI summaries."""
from math import sqrt
from scipy.stats import norm, t, f
from task_fmri import corr_p

# Wang Tables 3 and 4, baseline and follow-up means in ADHD and controls.
PET = {'caudate':(.80,.90,.76,.71), 'putamen':(.95,1.05,.88,.88),
       'ventral striatum':(.79,.96,.80,.89)}

def change(a,b,c,d):
    return b-a, d-c, (b-a)-(d-c), 100*(b-a)/a

def meta(d,z):
    half = norm.isf(.025)*d/z
    return 2*norm.sf(z), d-half, d+half

def interactions():
    return [f.sf(x,1,27) for x in (3.165,8.526,6.934)]

def percent_p(sd=False):
    se = 32/sqrt(18) if sd else 32
    return 2*t.sf(24/se,17)

if __name__ == '__main__':
    for name,row in PET.items():
        print(name,'ADHD, control, difference of changes, ADHD %',change(*row))
    print('24% p if 32 points is SE or SD',percent_p(),percent_p(True))
    print('Furukawa',interactions())
    for n,rs in [(86,[.27,.36,.20,.18]),(45,[.39,.35,.41]),(20,[.70,.50,.54])]:
        for r in rs:
            print('Volkow n, r, p with rounding limits',n,r,
                  *[corr_p(r+d,n) for d in (.005,0,-.005)])
    for d,z in [(.48,3.97),(.58,4.13)]:
        print('Plichta d, p, approximate interval',d,meta(d,z))
