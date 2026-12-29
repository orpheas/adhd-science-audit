"""Recalculate published summary tests. No participant-level observations."""
from scipy.stats import chi2, f


def results():
    # Bymaster et al., Results, Figure 2. Treatment terms only.
    for transmitter, df, statistic in [('NE',20,5.840),('DA',19,28.500),('5-HT',18,1.255)]:
        yield f'27 {transmitter} treatment p', f.sf(statistic,3,df)
    # Gizer et al., Table 1, prespecified directional tests.
    for marker, statistic in [('DAT1 10 repeat',3.66),('DAT1 intron 8',3.35),
                              ('DRD4 7 repeat',14.51),('DRD5 148 bp',7.73)]:
        p = chi2.sf(statistic,1)
        yield f'43 {marker} directional p', p/2
        yield f'43 {marker} two-sided p', p


if __name__ == '__main__':
    for label, p in results():
        print(f'{label} = {p:.8g}')
