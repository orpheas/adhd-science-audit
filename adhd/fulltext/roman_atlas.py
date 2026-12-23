"""Read AtlasReader 0.3.2 atlas files directly with nibabel."""
import csv
from pathlib import Path
import sys
import numpy as np
from caudate import studies, write

POINTS = [(-18,-40,22), (16,-32,42), (16,-32,44), (10,14,8)]


def compare(folder):
    import nibabel as nib
    source, = [r for r in studies(7) if r[0].startswith('Roman-')]
    assert source[1]==21 and source[2]==POINTS[:2]
    for atlas in ('aal','neuromorphometrics','harvard_oxford'):
        with (folder/f'labels_{atlas}.csv').open() as stream:
            labels = {int(r['index']):r['name'] for r in csv.DictReader(stream)}
        ids = [i for i,name in labels.items() if 'Caudate' in name]
        assert len(ids)==2
        img = nib.load(folder/f'atlas_{atlas}.nii.gz')
        data = np.asanyarray(img.dataobj)
        if data.ndim==4:
            assert data.max()>1 and data.max()<=100
            mask = data[...,ids].max(axis=-1)>=25
        else:
            mask = np.isin(data,ids)
        voxels = nib.affines.apply_affine(img.affine,np.argwhere(mask))
        for xyz in POINTS:
            ijk = np.rint(nib.affines.apply_affine(np.linalg.inv(img.affine),xyz)).astype(int)
            value = data[tuple(ijk)]
            if data.ndim==4:
                label = labels[int(value.argmax())] if value.max() else 'unassigned'
                prob = float(value[ids].max())
            else:
                label = labels.get(int(value),'unassigned')
                prob = ''
            distance = np.linalg.norm(voxels-xyz,axis=1).min()
            yield dict(atlas=atlas,x=xyz[0],y=xyz[1],z=xyz[2],label=label,
                       caudate_percent=prob,nearest_caudate_mm=round(distance,2))


if __name__=='__main__':
    write('roman_atlas.csv',compare(Path(sys.argv[1])))


def sample_check():
    from caudate import fit
    from peak_omissions import measure, PEAKS
    for size in (21,34):
        inputs = [(s,size if s.startswith('Roman-') else n,p,v) for s,n,p,v in studies(7)]
        _,p,_ = fit(inputs)
        for row in measure(p,PEAKS[7]):
            if row['neighbors']==6:
                yield dict(subjects=size,**row)
