# Checking the family study and the adult screener

[Run the calculations](family_screening.py) with `python family_screening.py`. These checks use the original articles and aggregate tables. Individual records were unavailable.

## Rank 53 · Does the DAT1 association depend on families missing a parent?

[Cook et al. (1995), pp. 994–996](https://europepmc.org/articles/PMC1801209?pdf=render) enrolled 56 families with 57 affected children, including eight with the broader UADD diagnosis. One family contributed two affected siblings. The 480 bp allele corresponds to ten repeats.

**The association survives a check restricted to complete families.** Table 3 contains 29 child records with both parents and 28 with one. Two ambiguous one-parent transmissions drop out, leaving 2 × 29 + 28 − 2 = 84 comparisons. Pooling the 200 and 440 bp alternatives as in the paper gives the following reconstruction.

| Parental contribution | 480 bp transmitted | 480 bp withheld |
|---|---:|---:|
| Heterozygotes in complete trios | 20 | 6 |
| Resolvable heterozygotes in parent–child pairs | 4 | 3 |
| Parents with two 480 bp copies | 48 | 48 |
| Total | 72 | 57 |

The three remaining homozygotes contribute an alternative allele to each row of Table 4. The resulting counts (12, 72) and (27, 57) reproduce Pearson χ²(1) = 7.513, p = .00612.

For a separate sensitivity check, count only informative transmissions in complete trios. The four parental rows give 1, 9, 10 and 0 transmissions of 480 bp versus 0, 1, 5 and 0 alternatives. Under independent 50:50 transmissions, the two-sided exact p is .00936. The sibling family is unidentified. Keeping one child per family can remove at most two favorable transmissions. Even the conservative 18 versus 6 gives p = .02266. This bound assumes independent families and Mendelian transmission under the null. The ADHD-only subset cannot be reconstructed by diagnosis from Table 3. The result remains a preliminary association in a selected sample. It cannot establish causation or independent replication.

## Rank 71 · What does the reported AUC of .90 measure?

[Kessler et al. (2007), cross-validation methods and Tables 3–6](https://europepmc.org/articles/PMC2044504?pdf=render) started with 20,011 health plan respondents, rescreened 668 and clinically interviewed 218. They oversampled screen positives, weighted the results and excluded people already receiving ADHD treatment. Both assessments relied on self-report.

**The .90 describes ranking across four score bands.** The authors combined categories after examining performance in this sample. Table 5 gives the weighted percentages of cases and noncases in each band. Normalizing the noncase column (99.9% after rounding), then counting a case above a noncase as one win and a tie as half, gives .89865. A separate sample would be needed to establish performance of these fixed bands elsewhere.

| Scoring rule | Sensitivity | Specificity | AUC |
|---|---:|---:|---:|
| Four bands of the 0–24 sum | varies by threshold | varies by threshold | .90 |
| Sum ≥14 | 64.9% | 94.0% | .79 |
| At least four of six items above their item thresholds | 39.1% | 88.3% | .64 |

For the sum cutoff, Table 5 gives 59.8 + 5.1 = 64.9% of cases and 5.8 + 0.2 = 6.0% of noncases above threshold. The binary AUC is the mean of sensitivity and specificity, matching Table 4. The reported sensitivity standard errors are 23.3 and 22.6 percentage points respectively. These estimates are imprecise. Table 6 projects a 30.0% probability of ADHD for scores 14–17 at 4% prevalence, assuming stable performance across populations. A high ranking AUC cannot provide an individual diagnosis.

The six-item alpha values are .63, .72 and .70. Retest correlations span .58–.77 for the 0–24 sum and .47–.67 for the 0–6 count. Applying the first range to all scoring methods would overstate stability for some comparisons.
