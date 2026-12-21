# Four fMRI classification studies and a check on repeat scans

## Alves et al. (2024) · What was held out?

[Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11486369/#pone.0305630.g002) gives **176/180 correct for the LSTM**, consistent with the 97.8% in [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11486369/#pone.0305630.t004). The unit matters. The paper describes 120 people, 20-second sliding windows, 600 selected connectivity matrices and 180 matrices reserved for testing. We could not establish whether every window from a given person stayed on one side of the split. The linked [code repository](https://github.com/Carol180619/Multiclass-ADHD-ASD) returned 404 during review. A participant-to-split manifest would resolve this. The figure alone supports accuracy on matrices. Generalization to new people remains unverified.

**A separate CNN comparison needs reconciliation.** Panel B gives 55 + 68 + 46 = 169 correct out of 180, or 93.9%, compared with 92.0% in Table 4. The actual row totals are 62, 68 and 50 rather than the 60 per class in the other five panels. The CNN's unweighted mean recall is 93.6%. Different test selections or averaging may explain the discrepancy. LR and SVM both give 167/180, consistent with 92.8%. The MLP and NB differences are under 0.1 percentage point and compatible with truncation. [All six calculations](metrics_alves.csv).

## Wang et al. (2023) · Demographic p-values

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9902465/#Tab2) states 373 ADHD and 402 control participants and specifies chi-square tests. We enumerated all binary counts compatible with rounding each displayed percentage to a whole point. The largest p-value across both ordinary Pearson and Yates-corrected tests is shown below.

| First category | ADHD vs controls | Printed p | Largest p at listed group sizes | Yates p using percentages as counts |
|---|---|---:|---:|---:|
| Female | 35% vs 56% | .005 | 2.11 × 10⁻⁸ | .004512 |
| Siemens scanner | 74% vs 88% | .019 | 3.50 × 10⁻⁶ | .019119 |
| Right-handed | 83% vs 95% | .013 | 1.10 × 10⁻⁶ | .012922 |

All three reported p-values reproduce to three decimal places by substituting **100 observations per group**. That is a possible explanation, not confirmation of the authors' workflow. The stated inclusion criteria also specify right-handedness while the table includes mixed handedness. Actual counts and code are needed. All three comparisons remain significant at .05 under the stated assumptions. The authors report nested cross-validation and adjustment for sex, scanner manufacturer, site and motion. The discrepancies do not by themselves invalidate the 69.16% classification result. [Full ranges](metrics_wang.csv).

## Sun et al. (2020) · Which group was positive?

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7071874/#T0001) lists 40 ADHD cases and 28 controls. Under one prediction per person, the reported sensitivity of 82.1%, specificity of 87.5% and accuracy of 85.3% fit exactly **if controls are positive**. That gives 23/28 correctly classified controls and 35/40 correctly classified cases. No integer solution fits all three rates with ADHD positive. Clarify the positive class before citing ADHD sensitivity.

[Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7071874/#F0002) reports the best result at 365 connections after evaluating 100 feature counts. The authors describe permutation testing of peak accuracy and consensus features across leave-one-out folds. This tests a different question from estimating accuracy on independent patients. A separate outer evaluation of feature selection and threshold choice would help establish generalization.

## Rezaei et al. (2022) · Effect of training-only feature selection

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9433545/#T2) reports 78.2% gradient boosting accuracy. In [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9433545/#T3) the authors address circular analysis by selecting features within training folds. Accuracy drops to **74.2%**, a four-point difference. Prefer the latter for interpreting the internal validation. Both are from a single center.

The text credits gradient boosting with the highest sensitivity in Table 2, but random forest has 87.5% versus 75.0%. The choice of metric matters for comparing models. This discrepancy does not change the accuracy ranking.

## Firouzi follow-up · Could repeat recognition alone explain 97.23%?

Under the [reconstructed original lists](VALIDATION.md), the mean possible overlap across the five S3 folds is 40.29%. Even granting perfect classification on every overlapping entry, matching a 97.23% average would still require **95.36% on the remaining entries**, weighting them by their contributions to the five equally weighted fold scores. With 50% performance elsewhere, the expected mean would be only 70.15%.

This is a hypothetical decomposition, not an estimate of actual generalization. It treats scores as continuous because [the printed average does not fit a single set of integer predictions](VOXELS.md). It uses the original supplement, before the additional exclusions in the public-run check. Other forms of leakage could affect even entries without repeated scans. The [nearest-neighbor experiment](OBSERVED_LABELS.md) demonstrates a possible shortcut but cannot explain the entire reported result. [Four scenarios](metrics_overlap.csv).

## Reproduction

Run `python imaging_metrics.py` from adhd/fulltext with SciPy. Figure and table values were transcribed from the linked articles. The overlap calculation uses imaging_folds.csv and the identity A = q + (1 − q)r, with q the average overlap share and r the accuracy required elsewhere assuming perfect recognition of repeats. Europe PMC records for the four new reviews showed no linked correction or retraction in the comment/correction fields at review. This metadata check is not exhaustive.
