"""Synthetic positive and negative controls for local feature retrieval."""
import cv2 as cv
import numpy as np
from imaging_scan import compare

def controls():
    rng=np.random.default_rng(42)
    def texture():
        return cv.GaussianBlur(rng.integers(0,256,(400,400),dtype=np.uint8),(7,7),1.6)
    a=texture()
    crop=a[20:310,50:340]
    variants=[crop,cv.flip(crop,1),cv.rotate(crop,cv.ROTATE_90_CLOCKWISE),
              cv.resize(crop,(360,360)),cv.convertScaleAbs(crop,alpha=1.3,beta=-30)]
    for v in variants:
        assert any(p['left']!=p['right'] for p in compare([a,v]))
    assert list(compare([np.hstack([crop,crop])]))
    assert not list(compare([a,texture()]))
    print('6 positive and 1 negative controls passed')

if __name__=='__main__':
    controls()
