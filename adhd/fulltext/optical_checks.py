"""Reconcile optical imaging figures and test sensitivity to multiple comparisons."""
from scipy.stats import f, t, false_discovery_control
from caudate import write
from diagnostic_checks import table

# Liao Figure 3, read from panels a through f
CIRCLES = {
    'ADHD-HC': {33, 50}, 'LD-HC': {22,23,33,38,39,41,48,50,51,52},
    'ODD-HC': {48}, 'LD-ADHD': {22,38,39,41,48,50,51}, 'ODD-ADHD': set(),
    'LD-ODD': {23,51,52}
}
N = dict(ADHD=90, LD=37, ODD=14, HC=24)


def lower_bound(pairs):
    """Minimum necessary ordinary ANOVA F, allowing pooled or Welch pair tests."""
    weights = dict.fromkeys(N, 0.)
    for pair, stat in pairs.items():
        a,b = pair.split('-')
        for x,y in [(a,b),(b,a)]:
            pooled = (N[x]+N[y])/(N[x]+N[y]-2)
            welch = N[y]/(N[x]-1)
            weights[x] += max(0, abs(stat)-.005)**2 * min(pooled, welch)
    return min(weights.values()) * 161/(3*165)


def adjust(rows):
    for row,q in zip(rows, false_discovery_control([r['p'] for r in rows]), strict=True):
        row['bh'] = round(float(q), 8)
    return rows


def liao():
    pairs, omnibus = [], []
    for suffix in ('','a'):
        channels, stats, printed = table(11443291, 'suppl3'+suffix)
        for ch,stat,p in zip(channels[1:],stats[1:],printed[1:],strict=True):
            omnibus.append(dict(channel=int(ch), F=float(stat), printed=p, p=f.sf(float(stat),3,161)))
        data = table(11443291,'suppl2'+suffix)
        for ts,ps in zip(data[1::2],data[2::2],strict=True):
            for ch,stat,p in zip(data[0][2:],ts[2:],ps[2:],strict=True):
                pairs.append(dict(pair=ts[0], channel=int(ch), t=float(stat),
                                  printed=p, circled=int(ch) in CIRCLES[ts[0]]))
    for row in omnibus:
        stats = {r['pair']:r['t'] for r in pairs if r['channel']==row['channel']}
        assert stats.keys()==CIRCLES.keys()
        row['F_floor'] = round(lower_bound(stats),6)
    return sorted(pairs,key=lambda r:(r['pair'],r['channel'])), adjust(omnibus)


def retinal():
    groups, correlations = [], []
    for label,a,b,stat,df,p in table(8721295,'t3-pi-2021-0167')[2:]:
        if not a:
            eye = label.split()[0]
            continue
        groups.append(dict(eye=eye,measure=label,t=stat,df=df,p=float(p),
                           p_from_t=2*t.sf(abs(float(stat)),float(df))))
    for idx,eye in [(4,'Right'),(5,'Left')]:
        rows=table(8721295,f't{idx}-pi-2021-0167')
        for i,row in enumerate(rows):
            if row[0]=='p':
                for sector,r,p in zip(rows[1],rows[i-1][1:],row[1:],strict=True):
                    correlations.append(dict(eye=eye,task=rows[i-2][0],sector=sector,
                                             r=r,p=float(p.strip('*'))))
    return adjust(groups),adjust(correlations)


def connectivity():
    for row in table(11651133,'t0003')[1:]:
        if len(row)==7:
            condition=row[0]
        a,b,_,_,stat,p=row[-6:]
        yield dict(condition=condition,first=a.split()[0],second=b.split()[0],
                   t=stat,printed=p,approx_p=2*t.sf(float(stat),84))


if __name__=='__main__':
    pairs,omnibus=liao()
    groups,correlations=retinal()
    for name,rows in [('liao_pairs',pairs),('liao_anova',omnibus),('kaymak_eyes',groups),
                      ('kaymak_correlations',correlations),('cui_links',connectivity())]:
        write(name+'.csv',rows)
