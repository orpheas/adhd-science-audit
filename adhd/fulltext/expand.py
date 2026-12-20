"""Fetch metadata and attempt PMC downloads independently, resuming from cache."""
from older_audit import batch,read,cf,CACHE,download

def groups():
    rows=read('history')
    ids=[r['pmid'] for r in rows if int(r['year'])<2000]
    for d in ['200','201']:
        ids.extend([r['pmid'] for r in rows if r['year'].startswith(d)][:500])
    seen=set(ids)
    for part in (ids,[r['pmid'] for r in rows if r['pmid'] not in seen]):
        for i in range(0,len(part),80):
            yield part[i:i+80]

def lookup(ids):
    try:
        return batch(ids)
    except (OSError,ValueError,KeyError) as e:
        print(ids[0],str(e),flush=True)
        return []

if __name__=='__main__':
    with cf.ThreadPoolExecutor(8) as files,cf.ThreadPoolExecutor(4) as api:
        tasks=[]
        for i,records in enumerate(api.map(lookup,groups())):
            tasks.extend(files.submit(download,r) for r in records if r.get('pmcid'))
            print(i,len(records),len(tasks),flush=True)
        for t in tasks:
            t.result()
