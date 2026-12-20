"""Exploratory comparison of the inferior views. Coordinates in published JPEGs."""
from hashlib import sha256
from pathlib import Path
import cv2 as cv
import numpy as np
from report import read

def panel(i,rect):
    r=read('spect_sources')[i]
    path=Path('cache')/r['pmc']/r['file']
    assert sha256(path.read_bytes()).hexdigest()==r['sha256']
    x,y,w,h=rect
    return cv.resize(cv.imread(str(path))[y:y+h,x:x+w],(140,160),interpolation=cv.INTER_LINEAR)

def compare(a,b):
    # Fixed interior avoids the black surround. Also compare local detail.
    for detail in (False,True):
        def process(im):
            x=im.astype('float32')
            if detail:x=x-cv.GaussianBlur(x,(0,0),4)
            return x
        x,y=map(process,(a,b))
        scores=cv.matchTemplate(y,x[20:-20,20:-20],cv.TM_CCOEFF_NORMED)
        print(round(float(scores[15:26,15:26].max()),3),end=' ')
    print()

if __name__=='__main__':
    for i,source,target,others,early in [
        (8,(4,56,145,168),(46,87,136,159),[(292,77,137,161),(536,80,134,166)],(19,9,180,208)),
        (9,(9,258,134,154),(43,268,148,162),[(295,262,138,166),(542,265,131,166)],(22,4,169,189))]:
        a=panel(23,source)
        for rect in [target]+others:compare(a,panel(33,rect))
        compare(a,panel(i,early))
