"""Audit printed imaging statistics against supplementary graphics and contrasts."""
from math import sqrt
from scipy.stats import f, t
from caudate import write
from diagnostic_checks import table

# Supplementary Figure S1, y coordinates of upper and lower caps, left to right.
# Order within each panel is combined, inattentive, typically developing.
CAPS = {
    'Ch4': [(1161,1792),(1170,1490),(1224,1496)],
    'Ch23': [(1218,1495),(1202,1753),(1215,1485)],
    'Ch34': [(1225,1567),(1235,1585),(1211,1414)],
    'Ch44': [(1181,1713),(1167,1660),(999,1537)],
    'Ch51': [(1246,1620),(1112,1678),(1050,1490)],
    'Ch52': [(1246,1636),(1214,1641),(1028,1474)]
}


def anova(means, sds):
    sizes = [28,39,24]
    mean = sum(n*m for n,m in zip(sizes,means))/91
    between = sum(n*(m-mean)**2 for n,m in zip(sizes,means))/2
    within = sum((n-1)*s*s for n,s in zip(sizes,sds))/88
    return between/within


def zhu():
    points, tests = [], []
    for row in table(10017865,'T4')[2:]:
        if len(row)<4:
            continue
        label = row[0]
        means,sds = zip(*[map(float,x.replace('−','-').split(' ± ')) for x in row[1:4]])
        raw = anova(means,sds)
        result = dict(measure=label, reported_F=row[4], reported_p=row[5],
                      p_from_F=f.sf(float(row[4]),2,88), F_from_table=raw,
                      p_from_table=f.sf(raw,2,88), F_from_plot='', p_from_plot='')
        if label in CAPS:
            centers, widths = [], []
            for group,m,s,(a,b) in zip(['TD','PI','C'], means,sds,reversed(CAPS[label])):
                center, width = (1380-(a+b)/2)/2500,(b-a)/5000
                centers.append(center)
                widths.append(width)
                points.append(dict(channel=label,group=group,upper_y=a,lower_y=b,
                                   mean=m,SD=s,figure_mean=center,figure_half_span=width))
            est=anova(centers,widths)
            result.update(F_from_plot=est,p_from_plot=f.sf(est,2,88))
        tests.append(result)
    return points,tests


def li():
    rows=table(8766417,'T3')
    def number(cell):
        return float(cell.split()[0].replace('−','-'))
    for i in range(3):
        a,b = [number(rows[5][k])-number(rows[3][k]) for k in (i+2,i+5)]
        u,v = [abs(number(rows[8][k])) for k in (i+2,i+5)]
        se1,se2 = a/u,b/v
        yield dict(channel=rows[2][i+1],TT_change=a,G_change=b,TT_t=u,G_t=v,
                   difference=round(a-b,4),TT_SE=se1,G_SE=se2,
                   independent_abs_stat=abs(a-b)/sqrt(se1**2+se2**2),
                   largest_abs_stat=abs(a-b)/abs(se1-se2))


def hai():
    for label,stat,df,d,p,sign in [('GABA',-.49,48,.13,.63,-1),
                                    ('Glutamate',-.17,49,.13,.87,1),
                                    ('Glx',.60,49,.17,.55,1)]:
        yield dict(measure=label,table_t=stat,df=df,table_d=d,table_p=p,
                   directional_p=t.sf(stat*sign,df),two_sided_p=2*t.sf(abs(stat),df),
                   implied_abs_d=abs(stat)*sqrt(1/25+1/(df-23)))


if __name__=='__main__':
    points,tests=zhu()
    write('zhu_caps.csv',points)
    write('zhu_tests.csv',tests)
    write('li_changes.csv',li())
    write('hai_tests.csv',hai())
