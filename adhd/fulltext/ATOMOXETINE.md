# Why did the parietal signal change more on atomoxetine?

[Four trials · Could one child account for the frontal result?](FRONTAL.md)

**The signal started lower on the atomoxetine day and ended almost level with placebo.** In Nagashima et al.’s oddball experiment, the right angular gyrus result (p = .028) answers whether the signal changed more on one day. It does not show that the children had meaningfully higher activation after taking the drug than after placebo.

Fifteen children with ADHD attended both sessions in this randomized crossover study. The researchers measured changes in oxygenated hemoglobin during a task before dosing and again 1.5 hours later. All values below are task responses in mM·mm. The precise values come from the tables, with pre-dose means inferred by arithmetic.

| Right channel 22 | Placebo day | Atomoxetine day | Drug day minus placebo day |
|---|---:|---:|---:|
| Before dosing, inferred | .032 | −.014 | −.046 |
| After dosing, published | .048 | .050 | +.002 |
| Change | +.016 | +.064 | +.048 |

[Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t004) gives the average of both pre-dose values (.009) and each post-dose mean. [Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t006) gives the difference in changes (+.048). Subtracting .048 from the post-dose gap of .002 gives the pre-dose gap of −.046. This uses the order in the Table 6 heading. The footnote describes the reverse subtraction. The plotted traces and the authors’ interpretation support the heading.

**The frontal result has a different pattern.** At right channel 10, the change difference of .127 comprises a pre-dose gap of −.041 and a post-dose gap of +.086. The frontal comparison of changes gives p = .001. The [earlier audit](ODDBALL.md) found no significant difference on the three task performance measures.

## Could a paired analysis of the two post-dose measurements change this reading?

For channel 22, even the most favorable pairing cannot make the post-dose gap statistically significant in an ordinary two-sided paired t test. The published SDs are .113 and .077. The SD of their paired differences cannot be smaller than the absolute difference between the SDs, even at perfect correlation. Allowing half a last digit of rounding on each input gives a minimum SD of .035 and a maximum mean difference of .003. With 15 pairs, absolute t is at most .003 × √15 / .035 ≈ .332, giving **p ≥ .7448** with 14 degrees of freedom.

This is a bound for a different question. The published change test remains nominally significant. A low starting value could reflect chance, visit order or other variation. The summaries cannot show whether regression toward the mean contributed. Resolving this would require paired measurements by visit and treatment sequence. The post-dose comparison alone cannot establish equivalence or rule out a drug effect.

## Reading the figures

We digitized the ten red group traces in [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#f3). Channel 22 shows the same pattern with two ways of reading the plotted baseline.

| Approximate drug minus placebo | Before dosing | After dosing |
|---|---:|---:|
| Relative to plotted zero | −.056 | +.004 |
| Subtracting each trace’s preceding baseline | −.062 | −.001 |

One vertical pixel represents roughly .0094 mM·mm. The post-dose gap is too small to resolve reliably in this image. At channel 10, the post-dose gap reads approximately +.113 or +.069, respectively. Neither reading can recover individual observations or verify the p values.

We located the strongest red line in each column by maximizing red minus the average of green and blue. In the 495 × 406 JPEG, each 50-second panel spans roughly 85 pixels with task onset near 12.5 seconds. We averaged columns 28–63 relative to each panel origin for the 4–25 seconds after onset and used columns 4–20 for the preceding 10 seconds. Shading, overlapping lines and sharp fluctuations limit precision.

## The appendix assigns the treated values to controls

The [appendix accompanying Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#x1) reports two healthy-control summaries. Both match the **post-atomoxetine ADHD column** of Table 4 exactly. [Section 3.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#sec3.2) agrees with Table 4’s actual controls.

| Channel | Control mean (SD) | Appendix “control” mean (SD) | Post-atomoxetine mean (SD) |
|---|---:|---:|---:|
| 10 | .065 (.056) | .074 (.080) | .074 (.080) |
| 22 | .067 (.062) | .050 (.077) | .050 (.077) |

Figure 4 displays uncorrected maps. The appendix also discusses correction across channels. Using the reported standardized effects times √15 as t statistics, a Bonferroni check across all 44 channels gives adjusted p ≈ .020 and .040 for the main control values, versus .143 and 1.000 for the appendix values. The paper does not spell out the divisor there. With only the two regions specified in [Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#sec2.6), both sets pass. The group labels merit correction, and the main control data still support the selected regions. This discrepancy provides no evidence of altered images.

## Reproduce the checks

[Pre-dose estimates and paired bounds](atomoxetine_gaps.csv) · [Waveform readings](atomoxetine_traces.csv) · [Correction sensitivity](atomoxetine_screen.csv) · [Code](atomoxetine.py)

The script uses transcribed table summaries and the original PMC JPEG, checked by SHA-256. Run with NumPy, Pillow and SciPy installed.

```sh
curl -fsSL https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cb96/4478726/bedaa4f3b836/NPh-001-025007-g003.jpg -o /tmp/4478726f3.jpg
python atomoxetine.py /tmp/4478726f3.jpg
python -m unittest test_atomoxetine
```
