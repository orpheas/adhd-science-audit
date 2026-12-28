"""Recheck Sayal and Kofler from the registered PDFs. Requires pdftotext and PyMuPDF."""
import hashlib
import math
import re
import statistics
import subprocess
import sys
from pathlib import Path

import fitz

from fulltext_scope import FULL


def prevalence(path):
    pages = subprocess.check_output(['pdftotext', '-layout', str(path), '-']).decode().split('\f')
    for start, end in [(30, 32), (33, 33), (34, 35)]:
        rows = re.findall(r'^ *(?:Centers for|\S+) +(?:19|20)\d\d +.+$',
                          '\n'.join(pages[start-1:end]), re.M)
        print(start, end, len(rows), len(set(' '.join(r.split()) for r in rows)))
    assert all(x in pages[29] for x in ('11.0%', '8.8%', '4.8%', '6.1%'))


def effects(page, right):
    lines = []
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            x, y = line['bbox'][:2]
            if (x > 300) == right:
                lines.append((x, y, line['spans']))
    for x, y, spans in lines:
        stem = ''.join(s['text'] for s in spans).strip().replace('−', '-')
        if not re.fullmatch(r'-?[0-2]\.\d', stem):
            continue
        for a, b, leaves in lines:
            if a > x + 10 and abs(b - y) < 3:
                for span in leaves:
                    for digit in re.findall('[0-9]', span['text']):
                        yield float(stem + digit), span['font'].endswith('.B')


def summarize(label, values):
    n = len(values)
    total = math.fsum(values)
    print(label, n, sum(v < 0 for v in values), values.count(0),
          *(f'{x:.3f}' for x in (total/n, statistics.median(values),
                                 (total-max(values))/(n-1), (total-min(values))/(n-1))))


def timing(path):
    with fitz.open(path) as doc:
        for index, n in enumerate((41, 283, 71, 52)):
            pairs = list(effects(doc[8 + 2*(index//2)], bool(index%2)))
            assert len(pairs) == n
            summarize(index+3, [v for v, bold in pairs])
        for style in (True, False):
            summarize('bold' if style else 'regular', [v for v, bold in pairs if bold == style])
        # Every possible one-leaf reassignment to match the reported group sizes.
        differences = []
        for i, (_, bold) in enumerate(pairs):
            if not bold:
                groups = [[v for j, (v, b) in enumerate(pairs) if (b or j == i) == flag]
                          for flag in (True, False)]
                differences.append(statistics.mean(groups[0])-statistics.mean(groups[1]))
        print('contrast bounds', round(min(differences), 3), round(max(differences), 3))
    for row in ((.19,.71,.24,-.51), (.01,.57,.11,-.56)):
        print('reliability', *(round(v/math.sqrt(.84*.76), 2) for v in row))
    print('age Q p', round(math.erfc(math.sqrt(11.42/2)), 6))


if __name__ == '__main__':
    for rank, check, path in zip(('28','92'), (prevalence,timing), map(Path, sys.argv[1:]), strict=True):
        if hashlib.sha256(path.read_bytes()).hexdigest() != FULL[rank]['sha256']:
            raise ValueError(f'Wrong source for rank {rank}')
        check(path)
