"""Audit reported thresholds and rounding in three optical brain imaging studies."""
from scipy.stats import norm, t
from caudate import write
from diagnostic_checks import table

# Results text, retaining precision for rounding intervals.
MEFF = {
    3: {'Premedication':'12.04', 'Post-MPH':'10.69', 'Postplacebo':'12.8'},
    4: {'Premedication':'12.82', 'Post-MPH':'12.15', 'Intermedication':'12.20'},
    5: {'Postplacebo':'12.97', 'Intraplacebo':'13.57'},
    6: {'Post-MPH':'12.44'}
}


def half_unit(s):
    return .5 * 10**(-len(s.split('.')[1]))


def kobayashi():
    for num, factors in MEFF.items():
        contrast = None
        for row in table(7201297, f't00{num}')[1:]:
            if len(row)==6 and row[0]:
                contrast=row[0]
            if not row[-1]:
                continue
            channel, _, _, stat, printed = row[-5:]
            factor=factors[contrast]
            v=abs(float(stat.replace('−','-')))
            m=float(factor)
            raw=2*t.sf(v,18)
            low=2*t.sf(v+half_unit(stat),18)*(m-half_unit(factor))
            high=2*t.sf(v-half_unit(stat),18)*(m+half_unit(factor))
            yield dict(table=num,contrast=contrast,channel=channel,abs_t=v,
                       printed=printed,Meff=factor,threshold=.05/m,raw=raw,
                       adjusted=raw*m,low=low,high=high,
                       decision='passes' if high<.05 else 'misses' if low>.05 else 'uncertain')


def wang():
    # Figures 5 and 6. Display precision differs between plots.
    for panel,r,p in [('5b','-.38',.038),('5c left','-.566',.001),
                      ('5c right','-.482',.007),('6 left','-.535',.002),
                      ('6 right','-.443',.014)]:
        def prob(x,df):
            return 2*t.sf(x*(df/(1-x*x))**.5,df)
        v=abs(float(r))
        yield dict(panel=panel,r=r,printed=p,ordinary=prob(v,28),partial=prob(v,25),
                   partial_low=prob(v+half_unit(r),25),partial_high=prob(v-half_unit(r),25))


def sutoko():
    # Magnitudes of the largest reported between-group z per Results passage.
    for label,z in [('States 3 and 4',3.18),('State 1 stimulus',2.76),
                    ('State 1 post-stimulus',1.99),('State 2 oxygenated',2.68),
                    ('State 2 deoxygenated baseline',2.97),
                    ('State 2 deoxygenated late',2.26)]:
        p=2*norm.sf(z)
        yield dict(comparison=label,max_abs_z=z,approx_p=p,
                   bonferroni_40=min(1.,40*p),best_case_40=min(1.,80*norm.sf(z+.005)))


if __name__=='__main__':
    for name,rows in [('kobayashi',kobayashi),('wang',wang),('sutoko',sutoko)]:
        write(name+'_thresholds.csv',rows())
