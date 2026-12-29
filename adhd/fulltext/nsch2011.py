"""Visser et al. Table 1 and Results. Pass the CDC archive path on the command line."""
import csv
from hashlib import sha256
from pathlib import Path
import sys
import pandas as pd

URL='https://ftp.cdc.gov/pub/Health_Statistics/NCHS/slaits/nsch_2011_2012/03_Dataset/nsch_2011_2012_puf.zip'
SHA='49acbd2f9fe6c2b38367777fc66185dc8067974ccf548ca9d0067cbbf6087775'


def estimates(d):
    w=d.NSCHWT
    age=d.AGEYR_CHILD
    base=age.between(4,17)&d.K2Q31A.isin([0,1])
    ever=base&d.K2Q31A.eq(1)
    valid=base&(~ever|d.K2Q31B.isin([0,1]))
    current=ever&d.K2Q31B.eq(1)
    # Match the medication header independently of the current status header.
    medication=base&(~current|d.K2Q31D.isin([0,1]))
    taking=current&d.K2Q31D.eq(1)
    sex=d.SEX.isin([1,2])
    for name,mask in [('all',sex),('male',d.SEX==1),('female',d.SEX==2),
                      ('4-10',sex&(age<=10)),('11-14',sex&age.between(11,14)),
                      ('15-17',sex&(age>=15)),('no sex filter',base)]:
        for label,den,num in [('ever',base,ever),('current',valid,current),
                              ('medication',medication,taking),
                              ('ever among current-status sample',valid,ever),
                              ('current among ever with valid answer',valid&ever,current),
                              ('medication among current',medication&current,taking)]:
            use=mask&den
            cases=use&num
            total=w[use].sum()
            count=w[cases].sum()
            yield (name,label,use.sum(),cases.sum(),f'{total:.3f}',f'{count:.3f}',f'{100*count/total:.6f}')


if __name__=='__main__':
    source=Path(sys.argv[1])
    if sha256(source.read_bytes()).hexdigest()!=SHA:
        raise ValueError(f'Check version against {URL}')
    data=pd.read_sas(source,format='sas7bdat',compression='zip')
    assert len(data)==95677
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['group','measure','n','events','weighted_total','weighted_events','percent'])
    writer.writerows(estimates(data))
