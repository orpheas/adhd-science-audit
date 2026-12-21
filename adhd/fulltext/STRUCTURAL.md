# Six widely cited structural MRI papers

**Two reports overstate the statistical precision of selected findings.** The frontal gray matter and average cortical thickness contrasts below still meet an unadjusted .05 threshold. A separate cerebrospinal fluid result is internally inconsistent. Two long-term studies draw on the same cohort and have unequal scan availability across groups.

We selected six historical papers with 105–262 citations each in the repository snapshot and accessible tables. These are targeted checks of archived PMC text. A discrepancy could originate in transcription, typesetting or conversion. We did not compare publisher proofs, inspect raw images or refit spatial models. These findings do not establish manipulation.

## Which results change?

### [Batty et al. · Gray matter by lobe](https://pmc.ncbi.nlm.nih.gov/articles/PMC2829134/)

The Results section reports F(1,47) = 6.67, p = .0013 for frontal gray matter after adjusting for brain volume. The upper tail gives **.01298**. Even allowing ±.005 in F gives .01295–.01301. The printed p is about tenfold too small. The parietal result reproduces (.03416 versus .034). For absolute volumes, all four p-values reproduce at printed precision using the stated degrees of freedom.

This matters for multiple comparisons. As a sensitivity check, controlling .05 across four adjusted lobes by Bonferroni gives .0125, which the recalculated frontal result narrowly misses. This is an illustrative family chosen for this audit. The authors’ analysis of the pars opercularis addresses another question.

### [Narr et al. · Average cortical thickness](https://pmc.ncbi.nlm.nih.gov/articles/PMC2891193/)

For global thinning with and without IQ adjustment, F(1,43) = 5.80 and 6.45 imply **.02039 and .01479**. Neither satisfies the stated bounds of <.02 and <.01 even allowing rounding in F. Both remain below .05. These calculations do not test the separate regional maps.

The archived text also pairs F(1,43) = 41 with p = .84 for cerebrospinal fluid. Taken literally this gives p ≈ 9.47 × 10⁻⁸, reversing the threshold decision. An F of .041 would give .8405. A dropped decimal is plausible but unverified. Check the original output before deciding whether there was a difference.

## How representative were the adult scans?

Both analyses follow the same original groups of 207 boys with ADHD and 178 male comparisons. Individual overlap is unknown. Different imaging modalities offer complementary evidence, but these papers cannot be counted as independent cohort replications.

| Report | Usable ADHD scans | Usable comparison scans | Difference in availability | Pearson p |
|---|---:|---:|---:|---:|
| [Proal et al. · Structural MRI, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3554238/#T1) | 59/207 (28.5%) | 80/178 (44.9%) | −16.4 points | .00081 |
| [Cortese et al. · Diffusion MRI, Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3720804/#T1) | 51/207 (24.6%) | 66/178 (37.1%) | −12.4 points | .00814 |

Proal’s 93 and 96 available participants lost 34 and 16 to exclusions. Cortese’s 61 and 83 diffusion scans lost 10 and 17 to quality checks. Our exploratory Pearson tests compare usable versus unavailable data from the original groups without continuity correction. They include losses before scanning and cannot attribute the gaps to image quality. Unequal selection limits generalization. Its effect on the estimated brain differences is unknown.

## Two longitudinal checks

- [Shaw et al. · Surface area, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10376909/#T1) · **Scan count confirmed.** The four waves total 465 + 236 + 106 + 30 = 837 scans from 465 children. Pooled two-sample tests from baseline summaries give p < .01 for all ten surface area contrasts. Eight absolute t values round to those printed. Right frontal and right occipital give 3.98 and 2.96 versus 4.1 and 2.9. These small discrepancies leave the .01 decisions unchanged. Baseline comparisons cannot verify modeled ages at peak area.
- [Shaw et al. · Adult outcomes, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5922431/#T1) · **Sex imbalance confirmed.** Men represented 37/55 (67%) of remitted participants and 16/37 (43%) of persistent participants. Pearson χ² = 5.23 gives p = .022. Two-sided Fisher p = .031 agrees with the printed .03. Both approaches support imbalance. The authors report examining sex interactions. These counts alone cannot determine whether sex explains any trajectory difference.

Run `python structural.py` and `python -m unittest test_structural` in this folder with SciPy. Inputs are manually transcribed. F checks condition on the printed degrees of freedom.
