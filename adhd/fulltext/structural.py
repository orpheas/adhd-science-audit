"""Recalculate selected results from six archived structural MRI papers."""
from scipy.stats import chi2_contingency, f, fisher_exact, ttest_ind_from_stats

# Shaw surface area Table 2. Total, frontal, temporal, parietal, occipital.
# ADHD mean and SD, control mean and SD, published absolute t.
AREA = [
    (99456,7579,102480,7651,4.3), (36291,3097,37472,3302,4.1),
    (24835,2119,25523,2112,3.5), (21549,2148,22188,2360,3.1),
    (12137,1399,12527,1438,2.9), (99230,7579,102103,7594,4.1),
    (36556,3302,37537,3212,3.2), (24747,2180,25441,2240,3.4),
    (21679,1973,22429,2360,3.7), (11455,1399,11800,1330,2.7)]
WAVES = [(234,231),(115,121),(60,46),(17,13)]
SEX = [[37,18],[16,21]]  # Shaw adult outcomes Table 1

def area_tests():
    for m,s,c,d,t in AREA:
        result = ttest_ind_from_stats(m,s,234,c,d,231)
        yield t, abs(result.statistic), result.pvalue

def retention(a,b):
    table = [[a,207-a],[b,178-b]]
    return a/207, b/178, chi2_contingency(table, correction=False).pvalue

def f_range(value,df,unit=.01):
    return tuple(float(f.sf(value+offset*unit,1,df)) for offset in (.5,0,-.5))

if __name__ == '__main__':
    print('Shaw scans',sum(map(sum,WAVES)))
    for row in area_tests():
        print('printed t, calculated |t|, p',*row)
    print('Shaw sex',chi2_contingency(SEX,correction=False)[:2],fisher_exact(SEX))
    for label,a,b in [('Proal',93-17-7-3-7,96-6-3-1-6),('Cortese',61-10,83-17)]:
        print(label,'usable fractions, Pearson p',*retention(a,b))
    for label,df,values in [('Narr',43,[5.80,6.45]),('Batty',47,[6.67,4.76]),
                            ('Batty absolute',48,[17.78,14.90,8.01,10.60])]:
        for value in values:
            print(label,value,'p min, central, max',f_range(value,df))
    print('Narr CSF as printed', f.sf(41,1,43),'hypothetical decimal',f.sf(.041,1,43))
