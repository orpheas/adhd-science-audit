"""Translation-only spot check for hit 184, OpenCV 4.11, frozen PMC JPEG."""
import hashlib
from pathlib import Path
import cv2 as cv
from report import read

row = next(r for r in read('imaging_sources')
           if r['pmc']=='PMC11539593' and r['file']=='gr3.jpg')
path = Path('cache') / row['pmc'] / row['file']
assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256']
image = cv.imread(str(path))
for y in (258,318):
    for channel in (0,2):
        for x in (15,76):
            patch = image[y:y+51,x:x+50,channel]
            for offset in (122,244):
                search = image[y-4:y+55,x+offset-5:x+offset+55,channel]
                scores = cv.matchTemplate(search,patch,cv.TM_CCOEFF_NORMED)
                print(x,y,'BR'[channel//2],offset,round(float(scores.max()),4))
