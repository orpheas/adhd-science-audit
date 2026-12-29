"""Molina et al., PMC3063150 Tables 1–3. Descriptive percentages only."""
from math import asin, sqrt

# Percentages in tenths of a percentage point (once, two or more).
# Each entry holds the four treatment arms, three trajectory classes,
# pooled MTA, local comparison group, and printed Table 3 effect size.
ROWS = {
    'Police': ([(421,112),(455,131),(315,111),(379,97)],
               [(404,122),(344,96),(523,123)], (390,109),(140,32),.47),
    'Arrest': ([(189,57),(224,103),(174,78),(229,67)],
               [(206,97),(179,49),(247,82)], (198,70),(116,26),.38),
}


def options(rates, cap, tolerance=1):
    """Integer counts. Include ties on either side of the rounding window."""
    for n in range(1,cap+1):
        a,b = [(n*r+500)//1000 for r in rates]
        if a+b<=n and all(2*abs(1000*k-r*n)<=tolerance*n
                          for k,r in zip((a,b),rates)):
            yield n,a,b


def totals(groups, cap, tolerance=1):
    pool={(0,0,0)}
    for rates in groups:
        pool={(n+m,a+c,b+d) for m,c,d in options(rates,cap,tolerance)
              for n,a,b in pool if n+m<=cap}
    return pool


def h(a,b):
    return 2*abs(asin(sqrt(a/1000))-asin(sqrt(b/1000)))


def effects(pair,control):
    return h(pair[0],control[0]),h(pair[1],control[1]),h(sum(pair),sum(control))


if __name__=='__main__':
    for name,(arms,classes,overall,control,printed) in ROWS.items():
        print(name)
        for group,rows in [('arms',arms),('classes',classes)]:
            for cap,tol in [(436,1),(579,1),(436,2)]:
                pool=totals(rows,cap,tol)
                matches=pool.intersection(options(overall,cap,tol))
                if cap==436 and tol==1:
                    any_rate=[100*(a+b)/n for n,a,b in pool]
                    print('Any event, percent',round(min(any_rate),2),round(max(any_rate),2))
                print(group,cap,'tolerance',tol*.05,'pool sizes',len(pool),'matches',len(matches))
        print('h once, repeated, any',*[round(x,3) for x in effects(overall,control)],'printed',printed)
