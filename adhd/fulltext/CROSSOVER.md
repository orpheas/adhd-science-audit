# Did children perform better when the brain signal changed?

[Four trials · Could one child account for the frontal result?](FRONTAL.md)

[Oddball trials · Do the behavioral findings hold up?](ODDBALL.md)

**Two trials found a frontal oxygenation change relative to placebo. Neither demonstrated a corresponding improvement on the task.** Across three small crossover trials, none of nine comparisons of response speed or accuracy reached even an unadjusted .05 threshold. The intervals allow both benefit and harm. These brief laboratory measures cannot settle whether treatment improves everyday ADHD symptoms.

We followed the two [misclassified control groups](MEDICATION_REVIEW.md) back to their original trials and added a guanfacine XR study using the same go/no-go task. Each child with ADHD received medication and placebo on separate occasions. Comparing pre-to-post changes within children removes the healthy controls from that calculation. The samples and analyses differ, so these results cannot rank the drugs.

## What the figures show

Functional near-infrared spectroscopy (fNIRS) measures changes in oxygenated hemoglobin near the brain surface. The channel numbers identify measurement locations on the probe array.

| Trial | Published figure | Drug versus placebo |
|---|---|---|
| Monden, methylphenidate | [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#f0010) shows group traces and two example children | [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#t0015) gives right frontal channel 10 change +.084 mM·mm (95% CI +.037 to +.131), p = .002, n = 16 |
| Nagashima, atomoxetine | [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#f0015) marks the post-dose trace | [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#t0015) gives right frontal channel 10 change +.074 (+.014 to +.134), p = .018, n = 16 |
| Ikeda, guanfacine XR | [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790846/#F3) highlights **channel 18**, over the right angular gyrus | The planned [channel 10 analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790846/#T3) gave F(1,8) = .010, p = .923 with 11 children after block exclusions. The [exploratory channel 18 test](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790846/#T4) gave p = .031 in 12 children and failed correction across channels, as the authors acknowledge. |

A small difference from healthy controls after dosing also cannot establish that the signal returned to normal. For atomoxetine the estimated control minus treated difference was +.021 mM·mm (95% CI −.032 to +.074). A claim of equivalence would require specifying how large a difference still counts as equivalent.

## How much did performance change?

Each cell gives the estimated change on medication minus change on placebo with a nominal 95% confidence interval. Positive accuracy differences favor medication. Negative reaction times indicate faster responses. Sources are the first two trials’ Table 3 above and [Ikeda Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790846/#T6).

| Drug | Go accuracy (percentage points) | No-go accuracy (percentage points) | Reaction time (ms) |
|---|---:|---:|---:|
| Methylphenidate | +1.98 (−2.35 to +6.31) | +0.03 (−5.94 to +6.00) | +0.84 (−28.09 to +29.77) |
| Atomoxetine | +1.20 (−1.30 to +3.70) | −0.70 (−4.16 to +2.76) | +13.80 (−18.81 to +46.41) |
| Guanfacine XR | −3.20 (−15.65 to +9.25) | −10.00 (−25.12 to +5.12) | −9.92 (−63.20 to +43.36) |

## Five atomoxetine comparisons need clarification

In [Nagashima Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#t0010), five of 12 absolute t statistics fall outside the ranges possible under independent tests with 16 children per group, allowing for rounding. The imaging methods explicitly specify independent tests. For behavior we use the same independent-group calculation as a check. All 12 analogous [Monden comparisons](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#t0010) fit their rounding ranges.

| Healthy controls compared with ADHD | Printed absolute t | Recalculated range |
|---|---:|---:|
| Before medication, channel 10 | 2.617 | 2.423–2.524 |
| After placebo, reaction time | .331 | .413–.422 |
| After atomoxetine, reaction time | .116 | .136–.146 |
| After placebo, no-go accuracy | .936 | .700–.807 |
| After atomoxetine, no-go accuracy | .834 | .679–.799 |

For the baseline signal, the printed t with 30 degrees of freedom gives p = .0138. The means and SDs give t = 2.473 and p = .0193, close to the printed .019. These probabilities fall on opposite sides of .05/3 if correcting across three conditions. The methods give .05 for the screened channel comparisons and the results mention Bonferroni correction without clearly stating that divisor. We retain the authors’ marginal classification pending clarification. All four behavioral comparisons remain nonsignificant. Pairing matched children could change the standard errors. Per-test sample sizes, pairing and original output would resolve this.

**The separate placebo comparison survives.** Table 3 assigns two stars to .018 although its key requires p below .01. The footnote also reverses the header’s subtraction order and describes a two-sample test. We follow the header and paired methods. The reported t(15) = 2.655 gives two-sided p = .01801, consistent with the results text at .05. The discrepancies warrant a reporting query. They provide no evidence of image fabrication.

## Reproduction

[36 tests and intervals](crossover_tests.csv) cover 24 healthy-control comparisons and 12 paired tests. The adjusted guanfacine channel 10 result is quoted separately because aggregate summaries do not recover its covariate adjustment. The paired standard error is the SD of within-child differences divided by √n. For independent groups we use √((SD₁² + SD₂²)/16) with 30 degrees of freedom. Intervals use Student t critical values. We allow half a last printed unit per input and conservatively bound the combined SD by the triangle inequality. The CSV retains source units for means and SDs and converts Ikeda accuracy estimates and intervals to percentage points. This checks published summaries and figure interpretation. Raw recordings and individual trial data were unavailable for verification.

Run from this directory with SciPy installed.

```sh
folder=$(mktemp -d)
for n in 3757725 4215398 10790846; do
  name=PMC$n.1
  curl -fsSL "https://pmc-oa-opendata.s3.amazonaws.com/$name/$name.xml" -o "$folder/$name.xml"
done
python crossover.py "$folder"
python -m unittest test_crossover
```
