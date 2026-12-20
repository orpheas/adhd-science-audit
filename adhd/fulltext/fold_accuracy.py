"""Enumerate integer errors compatible with Firouzi Table 8, baseline Skip-Vote-Net."""
import csv
from itertools import product
from math import floor
from statistics import mean, pstdev, stdev
from report import read

def enumerate_errors(ns,accuracy,sd):
    # All errors reduce the mean. Higher individual errors alone miss the target.
    limits=[floor(n*len(ns)*(100-accuracy+.005)/100+1e-10) for n in ns]
    counts=[0,0,0]
    for errors in product(*(range(k+1) for k in limits)):
        scores=[100*(n-e)/n for n,e in zip(ns,errors)]
        if abs(mean(scores)-accuracy)>.005000001:continue
        counts[0]+=1
        counts[1]+=abs(pstdev(scores)-sd)<=.005000001
        counts[2]+=abs(stdev(scores)-sd)<=.005000001
    return counts

if __name__=='__main__':
    with open('fold_accuracy.csv','w') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['table','fold_sizes','mean','sd','mean_matches','with_population_sd','with_sample_sd'])
        for j,(acc,sd) in enumerate([(95.34,4.64),(97.23,2.26),(98.18,3.64),(99.05,1.91)],2):
            name='S'+str(j)
            ns=[int(r['first']) for r in read('imaging_folds') if r['table']==name]
            assert len(ns)==5
            writer.writerow([name,' '.join(map(str,ns)),acc,sd,*enumerate_errors(ns,acc,sd)])
