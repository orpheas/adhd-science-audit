"""Single-publication sensitivity of all reported reduced gray matter peaks."""
import numpy as np
from caudate import fit, scenarios, studies, write
from caudate_extent import components, PEAKS


def measure(p, peaks):
    points = set(map(tuple, np.argwhere(p < .001).tolist()))
    for connectivity in (6, 26):
        groups = list(components(points, connectivity))
        coords = [np.asarray(list(g))*[-2, 2, 2]+[90, -126, -72] for g in groups]
        for cluster, xyz in enumerate(peaks, 1):
            distances = [(np.linalg.norm(g-xyz, axis=1).min(), len(g)) for g in coords]
            nearest = min((d for d,n in distances if n >= 7), default=None)
            yield dict(cluster=cluster, neighbors=connectivity,
                       largest_within_2mm=max((n for d,n in distances if d <= 2), default=0),
                       nearest_retained_mm=None if nearest is None else round(nearest, 3))


def results(fitter=fit):
    for f in (6,7):
        for name, data in scenarios(studies(f)):
            if name == 'volume-adjusted subset':
                continue
            _,p,_ = fitter(data)
            for item in measure(p, PEAKS[f]):
                yield dict(file=f, scenario=name, **item)


if __name__ == '__main__':
    write('peak_omissions.csv', results())
