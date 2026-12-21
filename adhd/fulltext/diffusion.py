"""Sensitivity checks on published summaries. No scan data required."""
from math import atanh, sqrt
from scipy.stats import norm, t, nct
from scipy.optimize import brentq

# Hamilton Table 2, in printed order
TRACTS = [.999,.399,.020,.617,.714,.090,.017,.430,.567]

def bh(values, alpha=.05):
    ordered = sorted(values)
    last = max([0]+[i for i,p in enumerate(ordered,1) if p <= alpha*i/len(values)])
    return ordered[:last]

# Onnink Table 3. Digit span, SAD, SART and delay discounting.
N = [212,206,190,190]
R = [
    [.136,-.105,-.223,-.140],[.039,-.127,-.068,-.051],
    [-.066,-.090,-.036,-.133],[.063,-.088,-.265,-.213],
    [.100,-.054,-.101,-.043],[.163,-.018,-.054,-.175],
    [-.054,.201,.160,.242],[-.063,.214,.072,.121],
    [-.108,.135,.094,.182],[-.099,.144,.071,.142],
    [-.033,.118,.033,.185]]

def partial(r,n):
    df = n-3-2
    return 2*t.sf(abs(r)*sqrt(df/(1-r*r)),df)

def contrast(a,n,b,m):
    # Independent partial correlations, three covariates in both groups
    se = sqrt(1/(n-6)+1/(m-6))
    return 2*norm.sf(abs(atanh(a)-atanh(b))/se)

def motion():
    # Nagel, assuming a two-sample pooled t test, group order unspecified
    scale = sqrt(1/16+1/20)
    bounds = [brentq(lambda delta: nct.cdf(-1.35,34,delta)-q,-6,6)*scale
              for q in (.975,.025)]
    return 2*t.sf(1.35,34), -1.35*scale, bounds

if __name__ == '__main__':
    print('Hamilton Bonferroni threshold, BH discoveries', .05/len(TRACTS), bh(TRACTS))
    print('Nagel p, standardized difference and 95% CI',motion())
    for i,row in enumerate(R,1):
        for j,(r,n) in enumerate(zip(row,N),1):
            p = partial(r,n)
            if p < .05:
                print('Onnink row, column, r, p, Bonferroni p',i,j,r,p,min(1,p*44))
    print('Group contrasts',contrast(-.179,90,-.288,100),contrast(.283,88,.032,102))
    # Lawrence Table 2, upper bounds for entries printed < .001
    for group,values in [('ADHD',[.001,.004,.006]),('siblings',[.001,.04,.04])]:
        print(group, 'vs controls at .006 and .05',*[sum(p<=a for p in values)
                                                   for a in (.006,.05)])
