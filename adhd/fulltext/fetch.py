import concurrent.futures as cf
import csv
import hashlib
import json
from pathlib import Path
import time
from urllib.parse import urlencode, quote
from urllib.request import urlopen
from urllib.error import HTTPError

CACHE = Path('cache')
CACHE.mkdir(exist_ok=True)
BASE = 'https://pmc-oa-opendata.s3.amazonaws.com/'
QUERY = ('SRC:MED AND (TITLE:ADHD OR TITLE:"attention deficit hyperactivity disorder") '
         'AND OPEN_ACCESS:y AND FIRST_PDATE:[2020-01-01 TO 2025-12-31]')


def get(url):
    for delay in (1, 3, 0):
        try:
            with urlopen(url, timeout=30) as resp:
                data = resp.read(16000001)
                if len(data)>16000000:
                    raise ValueError('size limit')
                return data
        except (OSError, HTTPError) as exc:
            if not delay or getattr(exc,'code',0)==404:
                raise
            time.sleep(delay)


def select():
    cursor = '*'
    records = {}
    while True:
        params = dict(query=QUERY,format='json',pageSize=500,cursorMark=cursor)
        page = json.loads(get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(params)))
        for r in page['resultList']['result']:
            if r.get('pmcid'):
                records[r['pmcid']] = [r['pmcid'],r['id'],r['firstPublicationDate'][:4],r['title']]
        if not page.get('nextCursorMark') or not page['resultList']['result']:
            break
        cursor = page['nextCursorMark']
    print(page['hitCount'],len(records),flush=True)
    with open('sample.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['pmc','pmid','year','title'])
        for year in range(2020,2026):
            pool=[r for r in records.values() if r[2]==str(year)]
            print(year,len(pool),flush=True)
            writer.writerows(sorted(pool,key=lambda r:hashlib.sha256(r[0].encode()).digest())[:380])


def asset(key):
    pmc,name=key
    path=CACHE/pmc/name
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        data=get(BASE+pmc+'.1/'+quote(name,safe=''))
        path.write_bytes(data)
    return path


def download(key):
    try:
        asset(key)
    except Exception as exc:
        print(key,str(exc),flush=True)


if __name__=='__main__':
    if not Path('sample.csv').exists():
        select()
    with cf.ThreadPoolExecutor(16) as pool:
        list(pool.map(download,[(r['pmc'],r['pmc']+'.1.xml') for r in csv.DictReader(open('sample.csv'))]))
