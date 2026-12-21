"""Spatial sensitivity of uncorrected ALE map intersections."""
from itertools import product
import numpy as np
from caudate import fit, scenarios, studies, write

# Tables 2 and 3, reduced gray matter contrasts only, in cluster order.
PEAKS = {
    7: [(26,6,6),(-58,6,-2),(16,-32,44),(-8,-10,48),(-22,-4,-26),
        (-26,16,-24),(10,30,-20),(2,22,-2),(28,70,-2),(-14,52,14),(-40,-6,56)],
    6: [(-48,-46,28),(-56,8,-16),(-26,-50,-32),(36,-64,-10),(-5,-20,5),
        (-14,14,6),(38,47,-12),(-56,-52,2),(52,-52,22),(20,39,40),
        (-48,-26,22),(10,14,8)]
}


def components(points, neighbors):
    steps = [v for v in product((-1,0,1), repeat=3)
             if any(v) and (neighbors == 26 or sum(map(abs,v)) == 1)]
    pending = set(points)
    while pending:
        stack = [pending.pop()]
        group = set(stack)
        while stack:
            x,y,z = stack.pop()
            for a,b,c in steps:
                v = x+a,y+b,z+c
                if v in pending:
                    pending.remove(v)
                    group.add(v)
                    stack.append(v)
        yield group


def extent(points, center, neighbors):
    # A connected intersection of size k belongs to a component of size
    # at least k in each input, so separate prefiltering is redundant.
    groups = list(components(points, neighbors))
    local = [g for g in groups if any(sum((a-b)**2 for a,b in zip(v,center)) <= 25 for v in g)]
    return dict(shared=len(points), clusters_ge7=sum(len(g)>=7 for g in groups),
                largest_local=max(map(len,local),default=0),
                at_peak=next((len(g) for g in groups if center in g),0))


def calculate(fitter=fit):
    from nimare.utils import get_template
    mask = get_template('ale_2mm','brain')
    assert np.array_equal(mask.affine, [[-2,0,0,90],[0,2,0,-126],[0,0,2,-72],[0,0,0,1]])
    maps = {}
    peaks = []
    rows = []
    for f in (6,7):
        for name,data in scenarios(studies(f)):
            _,p,center = fitter(data)
            for cutoff in (.001,.005):
                points = set(map(tuple,np.argwhere(p < cutoff).tolist()))
                maps[f,name,cutoff] = points
                if name == 'all' and cutoff == .001:
                    groups = list(components(points,6))
                    mm = [np.array(list(g))*[-2,2,2]+[90,-126,-72] for g in groups]
                    for i,xyz in enumerate(PEAKS[f],1):
                        distances = sorted((np.linalg.norm(g-xyz,axis=1).min(), -len(g)) for g in mm)
                        distance = min(d for d,n in distances if -n>=7)
                        ijk = np.linalg.solve(mask.affine,[*xyz,1])[:3]
                        inside = 'off grid'
                        if np.all(ijk==ijk.round()):
                            inside = bool(mask.get_fdata()[tuple(ijk.astype(int))])
                        peaks.append(dict(file=f,cluster=i,x=xyz[0],y=xyz[1],z=xyz[2],
                                          in_mask=inside,nearest_mm=round(distances[0][0],3),
                                          nearest_voxels=-distances[0][1],nearest_retained_mm=round(distance,3)))
    for (f,name,cutoff),points in maps.items():
        omission = name.startswith('omit ')
        if f == 7 and not omission:
            continue
        shared = points & maps[13-f,'all' if omission else name,cutoff]
        for neighbors in (6,26):
            rows.append(dict(file=f if omission else 'both',scenario=name,p=cutoff,
                             neighbors=neighbors,**extent(shared,center,neighbors)))
    return rows,peaks


if __name__ == '__main__':
    rows,peaks = calculate()
    write('caudate_extent.csv',rows)
    write('caudate_peaks.csv',peaks)
