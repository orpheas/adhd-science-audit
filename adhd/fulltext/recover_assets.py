"""Recover unavailable files by exact filename in Europe PMC archives."""
import io
import zipfile
from collections import defaultdict
from fetch import CACHE, cf, csv, urlopen


def recover(item):
    pmc,names=item
    try:
        url='https://www.ebi.ac.uk/europepmc/webservices/rest/'+pmc+'/supplementaryFiles'
        with urlopen(url,timeout=90) as response:
            data=response.read(32000000)
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            for name in names.intersection(archive.namelist()):
                if archive.getinfo(name).file_size<16000000 and '/' not in name:
                    (CACHE/pmc/name).write_bytes(archive.read(name))
                    (CACHE/pmc/(name+'.ebi')).touch()
    except (OSError,zipfile.BadZipFile) as exc:
        print(pmc,str(exc),flush=True)


if __name__=='__main__':
    missing=defaultdict(set)
    for r in csv.DictReader(open('assets.csv')):
        if r['selected']=='1' and not (CACHE/r['pmc']/r['file']).exists():
            missing[r['pmc']].add(r['file'])
    print(len(missing),flush=True)
    with cf.ThreadPoolExecutor(8) as pool:
        list(pool.map(recover,missing.items()))
