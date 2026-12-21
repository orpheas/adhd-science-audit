"""Rechecks of five historical resting-state MRI studies using published data."""
from itertools import product
from math import comb
from scipy.stats import f, chi2_contingency, ttest_ind_from_stats

# Fair, subtype prediction results. Procedure, subtype, accuracy, sensitivity, specificity
PREDICTIONS = [(5,'C',77.0,75,76.9),(5,'I',80.8,78.9,82.7),
               (8,'C',63.4,61.5,65.4),(8,'I',78.8,75,82.7),
               (10,'C',71.2,73.1,69.2),(10,'I',82.7,78.9,86.5)]

def check(row):
    procedure, subtype, acc, sens, spec = row
    # Nearest counts are conditional reconstructions, not observed labels.
    tp,tn = (round(52*r/100) for r in (sens,spec))
    rates = [100*(tp+tn)/104,100*tp/52,100*tn/52]
    return procedure, subtype, tp, tn, rates, [x-y for x,y in zip(row[2:],rates)]

def motion(a,b,c,d,precision,pooled=True):
    def p(x,s,y,t):
        return ttest_ind_from_stats(x,s,23,y,t,23,equal_var=pooled).pvalue
    corners = [p(*(x+delta for x,delta in zip((a,b,c,d),ds)))
               for ds in product([-precision/2,precision/2],repeat=4)]
    return min(corners),p(a,b,c,d),max(corners)

def tomasi():
    cases = [(10,12),(95,23),(26,11),(73,5)]
    controls = [(34,27),(46,51),(17,25),(71,45)]
    return [(sum(x for x,y in group)-m,sum(y for x,y in group)-w)
            for group,m,w in [(cases,7,1),(controls,6,6)]]

if __name__ == '__main__':
    for row in PREDICTIONS:
        print(check(row))
    print('Fair possible edges',comb(12,2))
    print('Fair movement',motion(.38,.27,.50,.43,.01))
    print('Tomasi final male/female',tomasi())
    print('Hulvershorn F and Pearson p',f.sf(.99,2,54),
          chi2_contingency([[16,2],[14,6],[15,4]]).pvalue)
    print('Hulvershorn retained',85-17-5,26-7)
    for pooled in [True,False]:
        print('Kucyi pooled?',pooled,motion(.091,.073,.066,.063,.001,pooled))
