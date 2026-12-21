"""Screen additional figures against one another and the earlier image library."""
import csv
import hashlib
from collections import Counter
from imaging_scan import load, compare
from report import read


def library():
    prior = [r for r in read('imaging_sources') if r['sha256']]
    extra = [r for r in read('followup_sources') if r['sha256'] and r['prior']=='0']
    rows = prior+extra
    assert len({(r['pmc'],r['file']) for r in rows})==len(rows)
    return rows,len(prior)


def screen():
    rows,start = library()
    images = [load(r) for r in rows]
    print('previous, additional',start,len(images)-start,flush=True)
    keys = [(x.shape,hashlib.sha256(x.tobytes()).hexdigest()) for x in images]
    print('duplicate grayscale frames',sum(keys[i] in keys[:i] for i in range(start,len(keys))),flush=True)
    hits={}
    for hit in compare(images):
        pair=tuple(sorted((hit['left'],hit['right'])))
        if pair[1]<start:continue
        if pair not in hits or hit['points']>hits[pair]['points']:
            hits[pair]=hit
    with open('followup_hits.csv','w') as stream:
        writer=csv.DictWriter(stream,fieldnames=['left','right','mirror','points','box1','box2'],lineterminator='\n')
        writer.writeheader()
        writer.writerows(sorted(hits.values(),key=lambda x:-x['points']))
    print(Counter('within' if rows[i]['pmc']==rows[j]['pmc'] else 'between' for i,j in hits))


if __name__=='__main__':
    screen()
