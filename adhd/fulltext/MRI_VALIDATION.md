# Does adding MRI improve ADHD classification?

Three studies answer different questions. One has a risk that test diagnoses influenced which brain regions the classifier used. A second shows that higher AUC can coexist with fewer ADHD cases detected. A third gives little evidence of additional benefit beyond parent and teacher ratings. These checks use published results and cannot establish misconduct or authenticate raw scans.

## Hsieh et al. (2023) · Test independence is in doubt

**The 83.24% accuracy is arithmetically plausible. Its interpretation as an unbiased test on new children needs verification.**

[Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10520784/#F1) places group comparisons and voting to choose brain regions before the 25% random test split. The methods describe 149 leave-one-out maps for 149 children, combining evidence across maps to decide which voxels to keep. Each child contributes to 148 of those 149 comparisons. If a single voted map was reused, the test children’s diagnoses contributed to feature selection even when the final classifier was trained without them. Choosing the number of principal components on training data would not undo that earlier step.

The figure also says over 30% of votes while the methods and Figure 2 say over 33%. With 149 votes those cutoffs require at least 45 and 50 votes respectively. Whether that changes the selected regions is unknown.

To resolve this, rerun the group comparisons, voting and seed selection exclusively within each training set, then apply those frozen choices to the held-out children. The paper also describes applying the procedure at Peking. That does not establish that the NYU maps and model were frozen and tested there unchanged. We cannot estimate how much the reported accuracy would change.

### What the counts show

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10520784/#T1) reports ten random splits of the NYU cohort of 73 ADHD and 76 control children. Assuming 18 ADHD and 19 control test observations per split gives 180 and 190 decisions. These can include multiple predictions for the same child.

* For the headline linear discriminant model, 151/180 and 157/190 reproduce 83.89% sensitivity and 82.63% specificity. Together they give 308/370 or 83.24% accuracy. The discussion rotates the three labels.
* All 28 rows for the four non-CNN classifiers fit that denominator order. **All seven CNN rows fit only the reverse order** under this fixed split assumption. For example, 76.32% and 76.67% match 145/190 and 138/180. Check class coding or split composition before comparing sensitivity across architectures.

We required all three rates to agree within 0.01 percentage point, allowing for truncation or rounding. The [35 reconstructions](mri_hsieh.csv) are compatible counts, not recovered predictions. Variable group sizes across splits could produce other explanations.

## Zhou et al. (2021) · Better ranking does not guarantee more detections

[Tables 3–4 and the supplemental workbook](https://pmc.ncbi.nlm.nih.gov/articles/PMC8477011/#T4) compare models on 116 ADHD and 116 matched controls. Adding structural MRI to resting-state functional MRI and diffusion imaging produced the following changes in Supplementary Table 5.

| Metric | Two scans | Three scans | Change |
|---|---:|---:|---:|
| AUC | .6897 | .6981 | +.0084 |
| Accuracy | 63.91% | 64.25% | +0.34 points |
| Sensitivity | 62.99% | 60.90% | −2.09 points |
| Specificity | 64.77% | 67.62% | +2.86 points |

The workbook reports p = .0076 for AUC and p = .2245 for accuracy. AUC measures ranking across thresholds. At the paper’s 0.5 threshold, the three-scan model correctly identified more controls but a smaller share of ADHD cases. This is a descriptive sensitivity decrease. Repeated splits reuse the same children.

**Supplementary Table 4 repeats 15 comparisons.** For each of five metrics the structural MRI block appears twice. The classifier, mean, SD, statistic and p-value match in each pair. The diffusion-only block expected from main Table 3 is absent. Its means remain available in the article, but the missing test results cannot be verified from this sheet. This does not invalidate the separate Table 5 comparison. [All 75 workbook rows](mri_zhou.csv) include the original Excel row numbers.

## Öztekin et al. (2021) · Three additional correct classifications under balanced folds

[Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8167232/#tbl0005) report 92.6% accuracy with parent and teacher ratings, 61.2% with left cortical thickness alone and 94.4% with ratings, demographics, cognitive tasks and MRI together. The full model's p below .001 tests performance against chance. It cannot isolate MRI’s contribution. The authors also note that diagnosis itself used information from parents and teachers.

Assuming five disjoint, nearly equal folds of 162 children and ordinary rounding, only 12 errors for ratings and nine for the full model fit the means. We enumerated the possible errors across three folds of 32 and two of 33, then checked [all ten possible overlaps](mri_oztekin.csv). Even if the combined model fixed three errors and introduced none, the two-sided exact McNemar p would be .25. This illustrative paired calculation assumes independent child outcomes. It is conditional on the fold design and does not model dependence from shared training sets. It supports the paper’s caution about incremental value and does not establish equivalence.

## Reproduce

Run `python mri_validation.py` with version 1 PMC XML in `cache/PMC<number>/PMC<number>.1.xml` for 10520784, 8477011 and 8167232, plus [Zhou’s workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8477011.1/Table_1.XLSX) in `cache/PMC8477011/`. The full-model accuracy was transcribed from Results. The [script](mri_validation.py) requires SciPy and openpyxl. Run `python -m unittest test_mri_validation` on the committed CSVs without downloading the articles.
