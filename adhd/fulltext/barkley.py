"""Aggregate checks for Barkley (1997) and two later full-text studies."""
from decimal import Decimal
from itertools import product


def reconstruct(n, percent):
    # Distance below 0.5 percentage point. No ties for n=55.
    return [k for k in range(n+1) if abs(100*k - percent*n)*2 < n]


def allocations():
    # PMC6204311 Fig 1. WM, inhibition, shifting, WM+I, WM+S, I+S, all, none.
    for cells in product(*(reconstruct(55, p) for p in (35,4,16,13,11,7,4,11))):
        w,i,s,wi,ws,si,all_three,none = cells
        if sum(cells) != 55 or 55-none != 49:
            continue
        totals = (w+wi+ws+all_three, i+wi+si+all_three, s+ws+si+all_three)
        if all(k in reconstruct(55,p) for k,p in zip(totals,(62,27,38),strict=True)):
            yield cells


def bounds():
    cells, = allocations()
    count = cells[0]+cells[4]
    # Enumerate assignments of these children across presentation groups.
    possible = [(c,h,i) for c,h,i in product(range(40),range(3),range(15))
                if c+h+i == count]
    return (min(c+h for c,h,i in possible), max(c+h for c,h,i in possible))


def changes():
    # PMC9763728 Tables 1 and 3. ICT before/after, CET before/after.
    for row in [('parent control','11.86','8.60','11.34','8.99'),
                ('teacher control','9.44','6.11','11.15','8.18'),
                ('parent negative emotionality','8.60','6.31','8.66','7.12'),
                ('teacher negative emotionality','4.96','3.67','5.98','4.38')]:
        a,b,c,d = map(Decimal, row[1:])
        yield row[0], a-b,c-d,(a-b)-(c-d)


if __name__ == '__main__':
    print('WCST reports', 8+4, 'of', 13+6)
    print('Figure 1 cells', list(allocations()))
    print('Combined plus hyperactive/impulsive bounds', bounds())
    for name,x,y,z in changes():
        print(name,x,y,z)
