# How often did ADHD classifiers identify the ADHD cases?

**Two MRI models correctly classified about two thirds of their test samples while missing more than half of the ADHD cases.** Their reported overall accuracies hold up. The distinction matters when citing performance for detecting ADHD. These studies used ADHD-200 data and should not be pooled as independent evidence.

| Study and comparison | ADHD identified | Comparison group correctly identified | Overall correct |
|---|---:|---:|---:|
| Dey, masked 3-cycle model | 38/78 (48.7%) | 81/93 | 119/171 (69.6%) |
| Sen, combined scans | 35/77 (45.5%) | 80/94 | 115/171 (67.3%) |
| Lim, ADHD vs healthy controls | 22/29 (75.9%) | 24/29 | 46/58 (79.3%) |
| Wiebe, selected 11 features | 14/18 (77.8%) | 15/18 | 29/36 (80.6%) |
| Luo, WeDA wearable | 52/55 (94.5%) | 54/55 | 106/110 (96.4%) |
| Luo, SNAP-IV in the same children | 42/55 (76.4%) | 44/55 | 86/110 (78.2%) |

These are separate study checks. Differences in participants, tasks, validation and class balance preclude a ranking. Except for Luo’s published counts, we reconstructed integer counts assuming one binary decision per participant. The repeated cross-validation study below needs a different calculation.

## Dey and Sen · MRI holdout tests

[Dey, Tables 1 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3499771/#T4). We reconstructed all four models at six sites. The best overall model missed 40 of 78 cases. At Kennedy Krieger, all four classified eight controls correctly and missed all three cases. That tiny subgroup cannot establish a stable site-specific rate. Across sites, all 24 accuracy entries agree within .01 percentage point. Of four pooled entries, the masked degree model gives 118/171 or 69.01% versus 69.05% printed. This small difference leaves the ranking intact.

[Sen, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5903601/#pone.0194856.t005). The combined MRI and fMRI model missed 42 of 77 cases. Its balanced accuracy was 65.3%, the mean of sensitivity and specificity. The reported training counts of 491 controls and 279 patients sum to 770 versus 776 stated. The authors describe balancing to 279 per group. The discrepancy does not affect the holdout reconstruction. Sen and Dey both report 171 test participants but differ by one in the class totals. We used each paper’s denominators.

## Lim · Three different labels for the same comparison

[Lim’s Results and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3656087/#pone-0063660-g001) support 75.9% sensitivity and 82.8% specificity for ADHD versus healthy controls. The discussion calls 81.5% and 77.4% sensitivity and specificity. Those values instead reproduce the positive and negative predictive values (22/27 and 24/31). Figure 2A’s caption reverses the two group rates. The [correction](https://journals.plos.org/plosone/article?id=10.1371/annotation/35f1ffa1-6f3f-42d7-8dc8-e8db569055ed) concerns figure placement.

We visually checked the [published JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC3656087.1/pone.0063660.g001.jpg). Seven ADHD crosses appear left of the dashed line, consistent with seven misses. One case marker could not be read and one control lies on the boundary at image resolution. We used the Results for the counts. The plot is a partial check. We did not infer exact probabilities.

The ADHD versus combined comparison group gives 23/29 and 36/48, or 76.6% ordinary accuracy and 77.16% balanced accuracy. The latter is close to the Results’ 77.1%. Figure 3B instead gives 78.2% overall. The ADHD versus autism comparison gives 25/29 and 16/19, supporting the reported 85.2% balanced accuracy.

## Wiebe · Uncertainty in a 36-person test

[Table 1 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11688437/#Fig3) describe a separate test sample. With all 76 features the model correctly classified 25 people. With 11 features it correctly classified 29. The gain comes from four more ADHD cases identified in aggregate. The selected model included no EEG features. Mean ages in the test groups were 36.1 and 25.9 years. We cannot quantify the contribution of age from summary data.

| Selected model | Printed interval | Independent 95% Wilson interval |
|---|---:|---:|
| Overall accuracy, 29/36 | 68–94% | 65–90% |
| Sensitivity, 14/18 | 64–92% | 55–91% |
| Specificity, 15/18 | 71–95% | 61–94% |

All six printed intervals across the two models can be reproduced by using 36 as the denominator in a normal approximation. We rounded the proportion and the half-width (1.96 times the standard error) separately to two decimal places. This numerical match does not establish the authors’ method. Sensitivity has only 18 cases and specificity only 18 controls. Using 36 for either would understate uncertainty. The Wilson intervals also use a different interval method. They describe sampling uncertainty under independent binary outcomes and do not account for model selection.

## Luo · Wearable versus rating scale

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214968/#Tab1) labels each group as 76, but the cells, abstract and Results give 55 per group. Table 2’s sensitivity and specificity headings appear reversed relative to the prose. The SNAP-IV cells imply 80.00% specificity (44/55) versus 80.36% in the text, and 77.19% negative predictive value (44/57) versus 77.59% in Table 2.

**The performance advantage in this sample survives these checks.** We enumerated every pairing consistent with the reported totals and ran two-sided exact McNemar tests. Sensitivity p ranges from .00195 to .02127, and specificity p from .00195 to .00635. Every pairing gives p below .05. The printed .021 and .002 are possible. The paper separately reports no significant AUC difference (p = .068). This study evaluated a wearable.

## Tan · Repeated cross-validation

[Tan, Tables 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5596085/#T2) used 20 rounds of ten-fold cross-validation with 117 ADHD participants and 98 controls. All 19 rows permit integer prediction totals consistent with sensitivity, specificity, accuracy and balanced accuracy simultaneously at the displayed precision. We pooled predictions across rounds only to check arithmetic. They repeat the same participants. The best combined functional-volume and demographic result is 67.7% balanced accuracy. The difference from the cited 51.6% comparison is 16.1 percentage points. This check cannot establish prospective diagnostic performance.

## Reproduce

Run `python diagnostic_checks.py` with the cached PMC XML for Dey, Tan and Luo, then `python -m unittest test_diagnostic_checks`. The [code](diagnostic_checks.py) includes manually transcribed published rates for Lim, Sen and Wiebe. We allow rounding to the displayed precision, with up to .0001 rate units for Sen and .00011 for Dey to accommodate truncation. No participant-level scans were available.

[Model counts](diagnostic_models.csv) · [Dey sites](diagnostic_sites.csv) · [Lim plot readings](diagnostic_lim_figure.csv) · [Wiebe intervals](diagnostic_intervals.csv) · [Luo pairings](diagnostic_paired.csv) · [Tan arithmetic](diagnostic_repeated.csv)
