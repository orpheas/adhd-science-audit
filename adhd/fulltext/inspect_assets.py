"""Read-only structural checks. Never execute formulas or output row values."""
import csv
from collections import Counter
import hashlib
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image
from fetch import CACHE


def tabular(path):
    if path.suffix.lower()!='.xlsx':
        with path.open(encoding='utf-8-sig',newline='') as stream:
            for row in csv.reader(stream,delimiter='\t' if path.suffix.lower()=='.tsv' else ','):
                yield 1,row,0,0
        return
    with zipfile.ZipFile(path) as book:
        if sum(x.file_size for x in book.infolist())>100_000_000:
            raise ValueError('expanded size')
        for sheet in book.namelist():
            if not re.fullmatch(r'xl/worksheets/sheet\d+\.xml',sheet):
                continue
            with book.open(sheet) as stream:
                for _,node in ET.iterparse(stream):
                    if node.tag.rsplit('}',1)[-1]!='row':
                        continue
                    cells=node.findall('{*}c')
                    errors=formulas=0
                    values=[]
                    for c in cells:
                        errors+=c.get('t')=='e'
                        formulas+=c.find('{*}f') is not None
                        v=c.findtext('{*}v') or c.findtext('{*}is/{*}t')
                        if v:
                            col=re.sub('[0-9]','',c.get('r',''))
                            values.append((col,c.get('t','n'),v))
                    node.clear()
                    yield sheet,values,errors,formulas


def inspect(path,kind):
    if kind=='figure':
        with Image.open(path) as image:
            if image.width*image.height>40000000:
                raise ValueError('pixel limit')
            pixels=image.convert('RGBA')
            digest=hashlib.sha256(str(pixels.size).encode()+pixels.tobytes()).hexdigest()
            return [digest,*pixels.size,'','','','','']
    seen=set()
    sheets=set()
    rows=duplicates=errors=formulas=0
    for sheet,values,e,f in tabular(path):
        errors+=e
        formulas+=f
        if not any(values):
            continue
        sheets.add(sheet)
        rows+=1
        if sum(bool(x) for x in values)>=3:
            digest=hashlib.sha256(repr((sheet,values)).encode()).digest()
            duplicates+=digest in seen
            seen.add(digest)
    return ['','','',len(sheets),rows,duplicates,errors,formulas]


if __name__=='__main__':
    with open('asset_checks.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('pmc file kind status source sha256 rgba_sha256 width height sheets rows repeat_rows error_cells formulas'.split())
        for r in csv.DictReader(open('assets.csv')):
            if r['selected']=='0':
                continue
            key=[r['pmc'],r['file'],r['kind']]
            path=CACHE/key[0]/key[1]
            try:
                digest=hashlib.sha256(path.read_bytes()).hexdigest()
                writer.writerow(key+['ok','EBI' if Path(str(path)+'.ebi').exists() else 'S3',digest]+inspect(path,key[2]))
            except Exception as exc:
                writer.writerow(key+[type(exc).__name__]+['']*10)
