# Could one child account for the frontal result?

[Trial registration · When did researchers choose the frontal measurement?](CHANNEL_REGISTRY.md)

**All four right frontal comparisons would remain significant at the nominal .05 level after removing any one child**, assuming the published paired statistics are accurate and the same channel and analysis are retained. The starting differences also leave a substantial gap after dosing in all four reports. The parietal result in the atomoxetine oddball study is more sensitive to both checks.

These crossover studies measured oxygenated hemoglobin while children performed a task. They compared each child’s change on medication with their change on placebo. This audit addresses the stability of that specific measurement. It cannot establish clinical benefit, rule out selective reporting, verify raw recordings or show that the four samples are independent.

## Do starting values explain the frontal changes?

Values are medication day minus placebo day in mM·mm. Subtracting the published difference in changes from the post-dose gap gives the implied pre-dose gap. The column headings and the plotted traces guide the direction where table footnotes conflict.

| Task and drug | Channel | Before | After | Difference in changes |
|---|---|---:|---:|---:|
| [Go/no-go, methylphenidate](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#t0010) | Frontal 10 | −.008 | +.076 | +.084 |
| [Go/no-go, atomoxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#t0010) | Frontal 10 | +.016 | +.090 | +.074 |
| [Oddball, methylphenidate](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#t003) | Frontal 10 | −.016 | +.049 | +.065 |
| [Oddball, atomoxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t004) | Frontal 10 | −.041 | +.086 | +.127 |
| [Oddball, atomoxetine](ATOMOXETINE.md) | Parietal 22 | −.046 | +.002 | +.048 |

On atomoxetine in the go/no-go study the frontal signal actually started **higher** on the drug day. Adjusting for that starting gap reduced the estimate. In the other three frontal comparisons, the drug day started lower and finished higher. The signs remain unchanged allowing .0005 rounding per printed value. Post-dose gaps are descriptive. A separate paired test of those gaps would require the covariance between visits.

## Checking the graphs against the tables

We digitized 16 red group traces across four papers, comparing each pair at the same time point. All eight drug-minus-placebo gaps have the same direction as the table calculations. The figures come from the same studies and cannot serve as independent replication.

| Source figure | Pre-dose gap from traces | Post-dose gap from traces |
|---|---:|---:|
| [Methylphenidate, go/no-go, Fig. 2c](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#f0010) | −.011 | +.081 |
| [Atomoxetine, go/no-go, Fig. 3c](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#f0015) | +.014 | +.091 |
| [Methylphenidate, oddball, Fig. 3c](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#f3) | −.014 | +.045 |
| [Atomoxetine, oddball, Fig. 3c](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#f3) | −.057 | +.113 |

The largest discrepancy is .027 for the last post-dose gap. That plot has sharp fluctuations, and the [alternative baseline reading](ATOMOXETINE.md) gives .069. The table estimate of .086 lies between those readings. We used plotted zero, sampled the strongest red line per column and averaged over approximately 4–24 seconds after task onset for go/no-go and 4–25 seconds for oddball. Pixel resolution, overlapping lines and baseline alignment limit precision. The tabulated statistics drive the sensitivity analysis.

## How much could dropping a child change significance?

The following bounds cover every possible set of within-child measurements consistent with the reported paired t statistic, allowing half a last digit of rounding. They apply to the **difference in changes**. The p ceilings are rounded upward to four decimal places.

| Source | Children | Published t | Maximum p bound after one removal | Number removable with p still guaranteed below .05 |
|---|---:|---:|---:|---:|
| [Go/no-go, methylphenidate](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#t0015) | 16 | 3.809 | .0041 | 4 |
| [Go/no-go, atomoxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#t0015) | 16 | 2.655 | .0374 | 1 |
| [Oddball, methylphenidate](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#t004) | 22 | 3.266 | .0077 | 3 |
| [Oddball, atomoxetine, frontal](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t006) | 15 | 3.998 | .0033 | 4 |
| [Oddball, atomoxetine, parietal](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t006) | 15 | 2.452 | .0575 | 0 |

For the parietal comparison a single removal could take p above .05. Whether any child actually does so requires individual data. Keeping channels fixed matters, especially in the methylphenidate oddball study, where [the researchers examined activation in treated children when selecting channel 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#sec3.2). These nominal tests do not account for that selection or for multiple comparisons.

### Derivation and reproduction

Rescale the n paired differences to sample SD 1 and orient their mean to be positive, so the mean is T/√n for the absolute original t statistic T. Remove k observations and retain m = n − k. If the removed deviations from the original mean sum to S, their sum of squares is at least S²/k. Centering the remaining values removes another S²/m. Thus the remaining mean is T/√n − S/m and its residual sum of squares is at most n − 1 − S²(1/k + 1/m). Minimizing the resulting squared t over feasible S gives the lower bound

```
t_remaining² ≥ (m − 1)/n × max(0, mT²/(n − 1) − k).
```

For one removal this simplifies to (n − 2)(T² − 1)/n when T exceeds 1. We evaluate the two-sided Student distribution with m − 1 degrees of freedom. [Tests](test_frontal.py) construct synthetic observations attaining the positive bounds. These observations serve only to check the calculation.

[Calculations](frontal_checks.csv) · [Trace readings](frontal_traces.csv) · [Script](frontal.py)

With NumPy, Pillow and SciPy installed, run the following from the report directory. The script checks the hashes of the PMC images and reads the earlier [go/no-go](crossover_tests.csv), [oddball](oddball_tests.csv) and [atomoxetine](atomoxetine_gaps.csv) summaries.

```sh
d=$(mktemp -d)
base=https://pmc-oa-opendata.s3.amazonaws.com
curl -fsSL "$base/PMC3757725.1/gr2.jpg" -o "$d/go3757725gr2.jpg"
curl -fsSL "$base/PMC4215398.1/gr3.jpg" -o "$d/go4215398gr3.jpg"
base=https://cdn.ncbi.nlm.nih.gov/pmc/blobs
curl -fsSL "$base/70a2/4478959/1894d4c14d20/NPh-001-015001-g003.jpg" -o "$d/4478959f3.jpg"
curl -fsSL "$base/cb96/4478726/bedaa4f3b836/NPh-001-025007-g003.jpg" -o "$d/4478726f3.jpg"
python frontal.py "$d"
python -m unittest test_frontal
```
