"""Polanczyk et al. 2014, PMC4817588. Diagnostic checks on published summaries."""
from scipy.stats import t, linregress

# Figure 1, 800 px wide original identified in hundred_images.csv.
# Approximate y centers read manually from the top. One list per year from
# 1985. Count each distinguishable center once, ignoring marker diameter.
CENTERS = [
    [73,162],[],[142,196],[54],[43,71], [211],[146,206],[150,156,196],
    [87,107,152,173,424],[105,407], [47,75],[77,149,173,198,260],
    [43,87,101,123,133,220,305],[54,106,110,115,130,296],
    [54,83,109,117,124,139,149,162,183,211,266,353],
    [40,47,90,109,128,183],[47,54,79,106,122,155,162,166,215],
    [29,56,75,110,118,178,203,307],[19,40,52,147,171,190,250],
    [41,113,133,137],[67,108,124,154,162,196,209,221,225,250],
    [56,71,110,116,215],[43,78,97,100,106,127],
    [86,151,184,190,193,225],[78],[58,71,89,97,102,144,148,176],
    [156,196,211],[116,121,131],
]
BINS = [(0,5,7),(5,10,13),(10,15,35),(15,20,36),(20,25,30),(25,28,14)]


def trend(offset=0):
    # The 1% and 10% ticks sit at y=243 and 86.5. Move centers in
    # opposite directions before/after the mean year for a reading check.
    years = [i for i, group in enumerate(CENTERS) for _ in group]
    mean = sum(years)/len(years)
    values = [10**((243-y+(offset if i>mean else -offset))/156.5)
              for i,group in enumerate(CENTERS) for y in group]
    return 10*linregress(years, values).slope


if __name__ == '__main__':
    for start,end,total in BINS:
        print(1985+start, 'visible',sum(map(len,CENTERS[start:end])), 'Table 1',total)
    print('Visible centers',sum(map(len,CENTERS)))
    print('Unweighted points/decade at -2, 0, +2 px',*[round(trend(i),3) for i in (-2,0,2)])
    for name,b,se,df in [('unadjusted',.03,.08,133),('adjusted',.02,.09,118),
                         ('without two influential studies',.0564,.077,116)]:
        # 135 studies, intercept and 5+1+3+6+1 slopes in full model.
        half=t.ppf(.95,df)*se
        print(name, '90% CI per decade',round(10*(b-half),3),round(10*(b+half),3))

def overlap_range():
    """Assume the shortfall in each bin is exactly superimposed observations."""
    from itertools import combinations_with_replacement
    import numpy as np
    stats = []
    for start,end,total in BINS:
        points = [(i,10**((243-y)/156.5)) for i in range(start,end) for y in CENTERS[i]]
        assert 0 < len(points) <= total
        # For fixed years the fitted slope is linear in each extra prevalence.
        # Thus a minimum or maximum at each year suffices for the extreme slopes.
        choices = [(i,fn(v for x,v in points if x==i))
                   for i in sorted(set(x for x,v in points)) for fn in (min,max)]
        group=[]
        for extra in combinations_with_replacement(choices,total-len(points)):
            x,y=np.array(points+list(extra)).T
            group.append([x.sum(),y.sum(),x@x,x@y])
        stats.append(np.array(group))
    sums = np.zeros((1,4))
    for group in stats:
        sums=(sums[:,None,:]+group).reshape(-1,4)
    sx,sy,sxx,sxy=sums.T
    slopes=10*(135*sxy-sx*sy)/(135*sxx-sx*sx)
    return slopes.min(),slopes.max()


if __name__ == '__main__':
    print('Exact overlap scenario, points per decade',*[round(i,3) for i in overlap_range()])
