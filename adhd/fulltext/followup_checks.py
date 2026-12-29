"""Numerical checks for the second batch of historical ranks 101–250."""
from math import sqrt
from scipy.stats import norm, f


def results():
    yield '115 variance (%)', 41.52+36.26
    yield '149 mean count difference', 27.4-26.9
    yield '156 retention gap (points)', 100*(136/178-135/207)
    yield '156 ADHD proportions among respondents, ratio', (30/135)/(7/136)
    yield '159 approximate SE of d', sqrt(1/1048+1/1081+.21**2/(2*(1048+1081-2)))
    yield '164 men, concurrent reduction (%)', 100*(1-.68)
    yield '164 women, concurrent reduction (%)', 100*(1-.59)
    for name, percent, odds in [('smoke',30.7,2.5),('lead',27.9,4.1),('either',46.2,3.3)]:
        yield '170 attributable % using rounded OR, '+name, percent*(odds-1)/odds
    for name, count, n in [('overall',57,366),('IQ >=70',40,319),('IQ <70',14,33)]:
        yield '174 event rate ratio '+name, (count/n)/(78/1047)
    yield '181 case count ratio', 606/252
    yield '181 prevalence ratio', 12.58/5.52
    for name, effect, lo, hi in [('symptoms',.16,-.23,.55),('arithmetic',.01,-.11,.13)]:
        yield '198 corrected interval midpoint '+name, (lo+hi)/2
        yield '198 approximate p '+name, 2*norm.sf(effect*2*norm.ppf(.975)/(hi-lo))
    # Table 3 gives 52 per group. Use nearest counts to account for rounded rates.
    for procedure, subtype, sensitivity, specificity in [
        (5,'C',75,76.9),(5,'I',78.9,82.7),(8,'C',61.5,65.4),
        (8,'I',75,82.7),(10,'C',73.1,69.2),(10,'I',78.9,86.5)]:
        correct = round(52*sensitivity/100)+round(52*specificity/100)
        yield f'201 procedure {procedure} ADHD-{subtype} accuracy (%)', 100*correct/104
    for name, z in [('all',3.97),('MID',4.13)]:
        yield '211 two-sided p '+name, 2*norm.sf(z)
    yield '213 baseline IQ omnibus p', f.sf(6.38,2,51)
    yield '214 trios', 423+909+732
    yield '214 lead two-sided p', 2*norm.sf(4.874)
    yield '232 change (points)', 10.2-6.1
    yield '232 relative increase (%)', 100*(10.2/6.1-1)
    yield '245 nominal p divided by threshold', 1e-5/5e-8
    yield '246 retained ADHD', sum([22,118,37,78])-8
    yield '246 retained controls', sum([61,97,42,116])-12


if __name__ == '__main__':
    for name, value in results():
        print(f'{name} = {value:.7g}')
