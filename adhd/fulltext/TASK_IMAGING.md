# Can the published brain measurements support the conclusions?

## Li et al. (2022) · A difference in treatment response by genotype remains unproven

The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8766417/#T3) compares 27 children with the T/T genotype and 11 carrying a G allele. After four weeks of methylphenidate, all three reported channels showed significant oxygenated hemoglobin increases in the T/T group. None reached significance in the smaller group. **Both groups increased by similar amounts.** A direct comparison of changes is needed to support a genotype effect.

| Channel | T/T change | G carrier change | Difference | Approximate SE of difference assuming independent estimates |
|---|---:|---:|---:|---:|
| 10 | 23.40 | 23.60 | −0.20 | 20.11 |
| 12 | 25.76 | 22.87 | 2.89 | 23.40 |
| 4 | 40.80 | 34.20 | 6.60 | 32.18 |

Values are week four minus baseline in units of 10⁻⁵ mM·mm. On channel 10 the smaller group actually increased slightly more. The table gives within-group tests. We could not identify a reported genotype-by-time contrast for these channels.

**Conditional check.** If the printed mean differences are the estimates tested by the mixed model, each standard error is the absolute change divided by the absolute t statistic. The standard error of their difference cannot be smaller than the absolute difference of those standard errors, even with perfectly correlated estimates. The largest possible absolute test statistics from the printed values are therefore about .03, .26 and .67 respectively. None approaches 1.96.

If the displayed means are descriptive and the tests use other adjusted contrasts, this calculation does not recover the fitted model. The necessary evidence is the interaction estimate and its uncertainty. The results leave room for differences and do not establish equal clinical response. [Contrast calculations](li_changes.csv)

## Zhu et al. (2023) · The supplementary graph changes the interpretation

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10017865/#T4) highlights six channels during a response inhibition task. Recomputing ordinary one-way ANOVA from the printed means and SDs for 28 typically developing children, 39 with predominantly inattentive ADHD and 24 with combined ADHD gives two apparent losses of significance. **The supplementary figure points to decimal errors in the table.**

| Channel | Reported F | F from printed summaries | Approximate F from Figure S1 |
|---|---:|---:|---:|
| 4 | 3.380 | 0.098 | 3.881 |
| 23 | 3.734 | 4.013 | 3.988 |
| 34 | 3.353 | 0.035 | 3.487 |
| 44 | 3.537 | 198.132 | 3.751 |
| 51 | 3.218 | 3.395 | 3.402 |
| 52 | 6.599 | 7.175 | 7.156 |

* On channel 4, the control and inattentive SDs are .544 and .6406 in the table. The plotted half-spans are about .0544 and .0640.
* On channel 34 the three printed SDs are .407, .7001 and .6839. The graph gives about .0406, .0700 and .0684.
* On channel 44 the control mean is printed as .4495, above the figure’s axis maximum of .4. The plotted center is about .0448.

All six graph-based estimates give nominal p below .05 with 2 and 88 degrees of freedom. None reproduces the reported F exactly. All four behavioral F statistics come within .004 using the table. The graph makes the channel differences plausible while leaving their exact magnitudes unresolved. These calculations cannot verify a correction across all 52 channels or establish which post hoc contrasts hold up.

**How we read the graph.** In [Supplementary Figure S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10017865.1/Data_Sheet_1.docx), the caption calls the bars “standard error (SD)”. Their lengths closely match the SD column for channels 23, 51 and 52. We therefore treated half-spans as SDs for this sensitivity check. We used the original 6701 × 2658 image, approximate zero at y = 1380 and 2500 pixels per unit. The midpoint between blue caps estimates the mean. The graph orders the groups differently from the table. [All 18 cap pairs](zhu_caps.csv) · [Ten ANOVAs](zhu_tests.csv)

## Hai et al. (2020) · Spectroscopy findings survive the choice of test

The [methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC7568198/#zld200153t1) specify one-sided tests expecting lower GABA, higher glutamate and higher combined glutamate and glutamine (Glx) in ADHD. The three published probabilities (.63, .87 and .55) match two-sided tests. The directional probabilities from the signed table statistics are .313, .567 and .276. Neither approach detects a difference.

For glutamate, t = −.17 with groups of 26 and 25 implies an absolute pooled Cohen’s d near .048, versus .13 reported. The means and SDs independently give about .051. This changes the estimated size of a small difference. The data do not establish equivalence. [Recomputed tests](hai_tests.csv)

## Reproduction

Run [task_imaging.py](task_imaging.py) with SciPy and version 1 PMC XML in `cache/PMC<number>/PMC<number>.1.xml` for 8766417 and 10017865. The script includes the transcribed cap positions and Hai statistics. Run `python -m unittest test_task_imaging` offline. These checks use published summaries and figures. They cannot authenticate underlying scans or establish misconduct.
