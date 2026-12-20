"""Use Europe PMC XML where versioned PMC files are unavailable."""
from fetch import CACHE, cf, csv, urlopen
import xml.etree.ElementTree as ET


def fallback(pmc):
    path=CACHE/pmc/'europe.xml'
    if path.exists() or path.with_name(pmc+'.1.xml').exists():
        return
    path.parent.mkdir(exist_ok=True)
    try:
        with urlopen('https://www.ebi.ac.uk/europepmc/webservices/rest/'+pmc+'/fullTextXML',timeout=65) as resp:
            data=resp.read(16000000)
        if ET.fromstring(data).findtext("./front/article-meta/article-id[@pub-id-type='pmcid']")==pmc:
            path.write_bytes(data)
    except (OSError,ET.ParseError) as exc:
        print(pmc,str(exc),flush=True)


if __name__=='__main__':
    with cf.ThreadPoolExecutor(10) as pool:
        list(pool.map(fallback, [r['pmc'] for r in csv.DictReader(open('sample.csv'))]))
