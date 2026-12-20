"""Retrieve Europe PMC review metadata, with paging and duplicate checks."""
import json
from urllib.parse import urlencode
from urllib.request import urlopen

QUERY = ('SRC:MED AND (TITLE:ADHD OR TITLE:"attention deficit hyperactivity disorder" '
         'OR TITLE:"attention deficit disorder") AND FIRST_PDATE:[2015-01-01 TO 2025-12-31] '
         'AND (PUB_TYPE:"Meta-Analysis" OR TITLE:"meta-analysis" OR TITLE:"systematic review" '
         'OR TITLE:"umbrella review")')


def fetch():
    cursor = '*'
    papers = {}
    while True:
        params = dict(query=QUERY, format='json', resultType='core', pageSize=150, cursorMark=cursor)
        with urlopen('https://www.ebi.ac.uk/europepmc/webservices/rest/search?' +
                     urlencode(params), timeout=120) as response:
            data = json.load(response)
        for record in data['resultList']['result']:
            papers[record['id']] = record
        print(len(papers), data['hitCount'], flush=True)
        if len(papers) == data['hitCount']:
            return papers
        cursor = data['nextCursorMark']


if __name__ == '__main__':
    from pathlib import Path
    Path('raw.json').write_text(json.dumps(fetch()))
