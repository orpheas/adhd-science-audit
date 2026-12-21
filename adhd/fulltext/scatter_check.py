"""Approximate digitization of Fassbender Figures 3 and 4, left panels.
Centers measured by eye in the original PMC rasters, top left origin.
"""
from math import atanh,sqrt
from scipy.stats import pearsonr, norm

ADHD = [(168,316),(186,318),(181,383),(239,335),(257,411),(270,402),
        (274,375),(308,171),(361,235),(378,237),(394,79),(511,158)]
CONTROLS = [(112,213),(124,403),(172,339),(174,297),(191,289),(218,260),
            (197,429),(221,395),(221,441),(223,428),(237,425),(241,387),(253,425)]

def estimate(points):
    x,y=zip(*points)
    return pearsonr(x,[-v for v in y]).statistic

def contrast(a,b):
    se = sqrt(1/(len(a)-3)+1/(len(b)-3))
    return 2*norm.sf(abs(atanh(estimate(a))-atanh(estimate(b)))/se)

# Figure 4, left panel. Coordinates on change scales.
CHANGE_ADHD = [(241,343),(262,349),(275,351),(278,359),(304,333),(319,378),
               (267,216),(315,78),(333,128),(382,238),(413,171),(505,134)]
CHANGE_CONTROLS = [(109,335),(218,374),(225,369),(223,312),(223,213),(238,392),
                   (255,342),(284,392),(295,377),(296,341),(304,436),(314,370),(369,165)]


def sensitivity(a,b):
    # Fisher contrast after omitting one plotted point from either group.
    values=[contrast(x[:i]+x[i+1:],y) for x,y in [(a,b),(b,a)] for i in range(len(x))]
    return min(values),max(values)


if __name__=='__main__':
    for a,b in [(ADHD,CONTROLS),(CHANGE_ADHD,CHANGE_CONTROLS)]:
        print('pooled, ADHD, control r',estimate(a+b),estimate(a),estimate(b))
        print('exploratory Fisher p and deletion range',contrast(a,b),sensitivity(a,b))
