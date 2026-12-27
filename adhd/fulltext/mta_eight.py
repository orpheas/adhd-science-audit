"""Reconcile endpoint-specific counts for Molina et al. (2009), PMID 19318991."""
from itertools import product

# Percentages in order: any ADHD, combined, hyperactive, inattentive.
ARMS = [(29.3,9.5,2.6,17.2),(32.7,9.9,2,20.8),(33,8.9,2.7,21.4),(25.7,6.7,2.9,16.2)]
CLASSES = [(28.1,7.2,3.3,17.6),(26.5,6.4,.9,19.2),(48.4,21,6.5,21)]
TOTAL = (30.2,8.8,2.5,18.9)


def counts(rates, limit):
    for n in range(1,limit+1):
        nums=[round(x*n/100) for x in rates]
        if nums[0]!=sum(nums[1:]):
            continue
        if all(abs(100*k/n-r)<=.050000001 for k,r in zip(nums,rates)):
            yield (n,*nums)


def reconcile(groups):
    # Use only the total sample size, not the symptom-row N for each arm.
    options=[list(counts(r,436)) for r in groups]
    totals=set(counts(TOTAL,436))
    for combo in product(*options):
        pooled=tuple(map(sum,zip(*combo)))
        if pooled in totals:
            yield combo,pooled


def medication():
    n,before,after,both=406,257,132,99
    cells=(both,before-both,after-both,n-before-after+both)
    return cells,100*(before-both)/before,100*(before-after)/before,100*(before-after)/n


if __name__=='__main__':
    print(medication())
    for groups in [ARMS,CLASSES]:
        print(list(reconcile(groups)))
