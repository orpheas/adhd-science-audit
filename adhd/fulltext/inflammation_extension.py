"""Run offline on the printed tables, or pass --verify to check archived files."""
import csv
from hashlib import sha256
from pathlib import Path
import sys
from urllib.request import urlopen
from scipy.stats import f

SITES = ('cg07086847', 'cg15547344', 'cg00508479')
ROOT = Path(__file__).resolve().parent


def inspect_supplement(data):
    lines = data.decode().splitlines()
    if 'adjP_interaction' not in lines[0] or 'CN_microglia1"' not in lines[1]:
        raise ValueError('Expected Meijer CN microglia interaction results')
    rows = [line.split() for line in lines[1:]]
    valid = [r for r in rows if len(r) == 12 and r[0].startswith('"CN_microglia')]
    return (len(rows), len(valid), len({r[1] for r in valid}),
            [s for s in SITES if s in data.decode()])


def verify():
    with (ROOT / 'inflammation_extension.csv').open() as fh:
        for record in csv.DictReader(fh):
            with urlopen(record['url'], timeout=60) as response:
                data = response.read()
            if sha256(data).hexdigest() != record['sha256']:
                raise ValueError('File changed, recheck source ' + record['url'])
            if record['kind'] == 'supplement':
                print(record['host'], 'lines after header, 12-field rows, unique sites, hits',
                      inspect_supplement(data))
            else:
                print(record['pmid'], 'full text hash matches')


if __name__ == '__main__':
    # Elsadek Table 2, TNF, pg/mL. Include rounding in minimum possible mean.
    for arm, low, high, mean, median, q1, q3 in (
            ('ADHD', 1.14, 6.64, 1.13, 1.24, 5, 8.7),
            ('Control', 1.48, 7.65, 1.18, 1.74, 4, 7.8)):
        lower = (79*(low-.005)+(high-.005))/80
        print(arm, 'minimum possible mean', round(lower, 4),
              'upper rounding bound', round(mean+.005, 4),
              'Q1 <= median', q1 <= median, 'Q3 <= maximum', q3 <= high)
    print('Meijer DGAT1 FDR as labeled', -1.11e-2, 'estimate/SE', round(.000809/.00126, 3))
    print('Chang SJ model df assuming complete data', 115+72-4-2)
    for df in (181, 219):
        print('df', df, 'TNF and IL-17 p', *(round(f.sf(x, 3, df), 4) for x in (2.12, .85)))
    if '--verify' in sys.argv:
        verify()
