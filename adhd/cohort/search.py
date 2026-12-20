"""Cross-check registry references against MEDLINE/PubMed title and abstract IDs."""
from urllib.request import urlopen
from urllib.parse import urlencode
import re
import json
from time import sleep


def search(ids):
    found = {key: [] for key in ids}
    for i in range(0, len(ids), 25):
        batch = ids[i:i+25]
        query = 'SRC:MED AND (' + ' OR '.join('TITLE_ABS:'+k for k in batch) + ')'
        params = dict(query=query, format='json', resultType='core', pageSize=500)
        url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urlencode(params)
        with urlopen(url, timeout=90) as response:
            data = json.load(response)
        rows = data['resultList']['result']
        assert len(rows) == data['hitCount']
        for r in rows:
            text = r.get('title','') + ' ' + r.get('abstractText','')
            for key in set(re.findall(r'NCT\d{8}',text.upper())).intersection(batch):
                found[key].append(r['id'])
        sleep(.25)
    return found


if __name__ == '__main__':
    import sys
    ids = sorted(r['protocolSection']['identificationModule']['nctId']
                 for r in json.load(open(sys.argv[1])))
    print(json.dumps(search(ids), indent=2))
