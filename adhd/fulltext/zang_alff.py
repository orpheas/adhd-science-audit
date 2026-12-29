"""Reproduce the published Zang et al. Figure 3 / Table 1 comparison."""
import hashlib
from io import BytesIO
from itertools import product, combinations
from pathlib import Path
import sys

import fitz
import numpy as np
from PIL import Image
from scipy.stats import t

SHA = '6da7b3eedaaddab7df3ffb48fe0c35e5fde0ded4d072ec83b7d1fe26a22a170e'
VOLUME = np.array([2295,1296,1215,702,675,648,594,540,486,432,378])
T = np.array([-3.687,-4.002,3.823,-4.604,-3.197,3.362,3.789,3.828,-3.836,-4.058,3.397])
X = [[134,196,264,324,394,457,524,588,654,729,795],
     [153,211,284,343,412,477,541,606,673,746,813]]


def bars(rgb):
    # Scan for horizontal caps in the two series and use the outermost two.
    # Exclude the red legend above the sixth control point.
    red, green, blue = rgb.transpose(2,0,1).astype(int)
    caps = []
    for group, contrast in enumerate((blue-red, red-blue)):
        for x in X[group]:
            y0 = 610 if x == 477 else 515
            y = np.flatnonzero((contrast[y0:, x-8:x+9] > 44).sum(axis=1) >= 7) + y0
            runs = np.split(y, np.flatnonzero(np.diff(y)>1)+1)
            if len(runs) != 3:
                raise ValueError(f'Check caps at x={x}')
            caps.append([runs[0].mean(), runs[-1].mean()])
    return np.hstack(np.split(np.array(caps), 2))


def peak(caps):
    # Vertical offset and pixels per unit cancel in the t ratio.
    a,b,c,d = np.asarray(caps).T
    return (a+b-c-d)/np.sqrt((12*(b-a)**2+11*(d-c)**2)/23*(1/13+1/12))


def repeated_masks(rgb):
    # Only the coloured overlay, excluding grayscale anatomy and text.
    r,g,b = rgb[:512].astype(int).transpose(2,0,1)
    mask = (b-r > 60).astype(int) - (r-b > 60).astype(int)
    tiles = [mask[j*128:(j+1)*128,i*108:(i+1)*108]
             for j in range(4) for i in range(5 if j==3 else 8)]
    active = [(i, tile) for i,tile in enumerate(tiles) if np.count_nonzero(tile)>=10]
    hits = [(i,j) for (i,u),(j,v) in combinations(active,2)
            if np.array_equal(u,v) or np.array_equal(u,v[:,::-1])]
    return len(active), hits


def main(file):
    if hashlib.sha256(file.read_bytes()).hexdigest() != SHA:
        raise ValueError('Expected the registered 2007 PDF')
    with fitz.open(file) as doc:
        rgb = np.asarray(Image.open(BytesIO(doc.extract_image(92)['image'])))
    assert rgb.shape == (826,866,3)
    print('Active tiles and exact or reflected matches', repeated_masks(rgb))
    caps = bars(rgb)
    values = peak(caps)
    extremes = np.array([peak(caps+shift) for shift in product((-1,1), repeat=4)])
    p = 2*t.sf(abs(T), 23)
    print('Voxels, printed t, pixel t, low corner, high corner, recalculated p')
    for row in zip(VOLUME//27, T, values, extremes.min(0), extremes.max(0), p):
        print('%d %.3f %.3f %.3f %.3f %.7f' % row)
    print('Voxels', VOLUME.sum()//27, 'maximum family at .05', int(.05/p.min()))
    print('Two-sided .01 critical t', t.isf(.005,23))
    print('Pons IQ p', 2*t.sf(.57*np.sqrt(11/(1-.57**2)),11))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
