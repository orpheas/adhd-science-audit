# Rank 55 · How much evidence supports each substance outcome?

[Lee et al., full article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3180912/) · [64 plotted study estimates](substance_effects.csv) · [Calculations](substance.py)

**The pooled associations reproduce. The paper’s numerical assurance about unpublished studies does not follow from the method it describes.** For cocaine abuse or dependence, one study supplies nearly half the weight. The other four studies together are compatible with both no association and a substantial increase. There is no independent reason here to exclude the influential study.

## Reconstructing the eight forest plots

We transcribed the printed numbers in Figures 1–8. Figure 6 already excludes Gignac, accounting for the difference between 64 plotted rows and 65 effects in the methods. We could not independently reconstruct the original ten-study cannabis disorder estimate of 2.29. The paper reports random effects and inverse variance weighting. We used DerSimonian–Laird on log odds ratios with standard errors from log interval widths divided by 3.92. The paper does not specify every implementation detail. Small discrepancies are expected from rounded inputs.

| Figure and outcome | Published OR | Recalculated OR (95% CI) | Modified Hartung–Knapp 95% CI |
|---|---:|---:|---:|
| 1 · Ever used nicotine | 2.08 | 2.076 (1.657–2.599) | 1.593–2.705 |
| 2 · Nicotine dependence | 2.82 | 2.816 (2.410–3.290) | 2.365–3.354 |
| 3 · Ever used alcohol | 1.27 | 1.272 (0.854–1.893) | 0.700–2.311 |
| 4 · Alcohol abuse or dependence | 1.74 | 1.738 (1.374–2.198) | 1.330–2.270 |
| 5 · Ever used cannabis | 2.78 | 2.785 (1.637–4.739) | 1.351–5.743 |
| 6 · Cannabis abuse or dependence after exclusion | 1.58 | 1.579 (1.164–2.144) | 1.103–2.262 |
| 7 · Cocaine abuse or dependence | 2.05 | 2.044 (1.375–3.039) | 1.166–3.585 |
| 8 · Unspecified drug abuse or dependence | 2.64 | 2.635 (1.763–3.939) | 1.556–4.465 |

The sensitivity column uses a t critical value with k−1 degrees of freedom and floors the variance multiplier at one. Rows across outcomes can share participants. We estimated no combined effect across substances.

## What changes under stress tests?

- **Cocaine.** Removing Lambert (49.7% of the weight) gives 1.72 (0.99–3.01). No other single omission in Figure 7 brings the normal interval across one. The lower limit is close to one and sensitive to rounding. The modified interval is 0.70–4.27 after that omission. The five-study result still supports a positive association.
- **Alcohol use.** Omitting Molina 2007 gives 1.47 (1.05–2.07), but the modified interval spans 0.83–2.63. With all five studies the data leave considerable uncertainty. The study cannot establish equivalent lifetime drinking rates.
- **Cannabis disorder.** The nine-study result survives every further single omission with normal intervals. Removing August gives 1.42 (1.05–1.91), with a modified interval of 0.99–2.04.

### Can four unpublished studies erase the cocaine result?

[The publication bias paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC3180912/#P19) gives four and invokes Orwin’s method, with target OR 1 and missing studies also at OR 1. For a positive log effect and finite positive weights, adding zero log effects leaves the weighted mean positive. No finite number reaches that target. The stated calculation cannot support any of the seven numerical thresholds. A confidence interval can include one while the mean remains above one.

As a separate sensitivity test we added hypothetical studies at OR 1 and re-estimated heterogeneity each time. The normal 95% interval first includes one after **three** studies with the precision of the most precise cocaine study, or **26** at the median precision. These scenarios demonstrate dependence on precision. They do not estimate how many studies are missing or show that publication bias occurred.

## Checking the input data

[The methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3180912/#P10) print (a+d)/(b+c). The conventional odds ratio is ad/(bc). Several rows fit the conventional calculation. For example, Fischer 2002 has the same 1.57 (0.82–3.03) in Figures 6, 7 and 8. Of all positive integer tables with Table 1 totals 147 and 73, only 45 and 16 events reproduce the three rounded numbers using conventional log Wald limits. The printed formula would give 102/118 ≈ 0.86. These are candidate counts under assumptions. The three identical estimates warrant checking the extraction sheet for outcome specificity. We cannot infer copying or a computational error from this repetition.

We also checked [Molina et al. 2007, Table 1 and assessment methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC2680082/#T1), the full study cited in the alcohol plots. The analysis table covers 163 ADHD and 120 comparison adolescents, plus 195 and 118 young adults. The review lists 364 and 240 for the cohort. The age groups differ substantially in drinking prevalence.

Using each column’s nominal denominator, the lifetime use percentages imply about 224/358 versus 153/238 across ages. Substituting that crude OR of 0.93 for 0.67 yields a pooled 1.28 (0.92–1.80). Combining mutually exclusive abuse and dependence percentages gives approximately 9.3% versus 0% in adolescents and 25.7% versus 26.3% in adults. Across ages this gives an illustrative OR of 1.49 in place of 0.95 and a pooled 1.78 (1.47–2.16). Neither substitution changes the pooled inference. Age restrictions, differing assessments and outcome-specific missing data preclude treating these scenarios as corrections.

Run `python substance.py` with SciPy. These are aggregate data checks. Participant data and the authors’ extraction file were unavailable.
