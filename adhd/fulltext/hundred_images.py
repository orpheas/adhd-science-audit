"""Run from fulltext with opencv-python-headless 4.11.0.86. Supply a cache directory."""
import csv
import hashlib
from pathlib import Path
import sys
from urllib.request import urlopen
import cv2 as cv
from imaging_scan import compare


def screen(directory):
    directory.mkdir(exist_ok=True)
    with open('hundred_images.csv') as f:
        rows = list(csv.DictReader(f))
    images = []
    for row in rows:
        path = directory / row['file']
        if not path.exists():
            path.write_bytes(urlopen(row['url'], timeout=30).read())
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256']
        images.append(cv.imread(str(path), cv.IMREAD_GRAYSCALE))
    for hit in compare(images):
        print('match', hit)
    # Test each known pair separately so the decoys do not displace natural matches.
    for i, im in enumerate(images):
        h,w = im.shape
        crop = im[h//10:9*h//10,w//10:9*w//10]
        for kind, changed in [('crop',crop), ('mirror',cv.flip(crop,1)),
                              ('scale',cv.resize(crop,None,fx=.75,fy=.75,interpolation=cv.INTER_AREA))]:
            found = any(x['left']!=x['right'] and x['mirror']==int(kind=='mirror')
                        for x in compare([im,changed]))
            print(i,kind,int(found))


if __name__ == '__main__':
    screen(Path(sys.argv[1]))
