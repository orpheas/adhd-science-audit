# Did the oddball trials show better attention?

[Four trials · Could one child account for the frontal result?](FRONTAL.md)

[Atomoxetine · Why did the parietal signal change more?](ATOMOXETINE.md)

**The methylphenidate study reports two significant behavioral differences against placebo. Both depend on which cutoff applies.** Its response percentages also fail a basic arithmetic check. The separate frontal imaging result holds up in both oddball studies.

The task asks children to respond to frequent standard stimuli and rare targets. We checked the two Nagashima oddball papers identified in the [medication review](MEDICATION_REVIEW.md), then compared their frontal imaging results with two [go/no-go trials](CROSSOVER.md). These are four reports. We cannot establish whether all participants were distinct.

## Two different significance rules in the methylphenidate paper

[Section 2.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#sec2.3) sets a behavioral threshold of .05/2 = .025. [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#t004) instead labels p below .05 with one star. Its two starred behavioral results compare the pre-to-post change on methylphenidate with the change on placebo in 22 children.

| Target outcome | Reported t | Two-sided p, 21 df | At .05 | At .025 |
|---|---:|---:|---|---|
| Reaction-time variability relative to mean | 2.230 | .03679 | Pass | Miss |
| Wrong-button responses | 2.171 | .04154 | Pass | Miss |

The other eight behavioral tests miss both thresholds. The authors may have intended the correction only for the two comparisons with controls, as suggested by the [Table 3 legend](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#t003). The methods do not specify that exception. The Table 4 heading also says medication minus placebo while its note describes placebo minus medication. Reversing the subtraction flips the sign and leaves the two-sided p unchanged. The reported numbers alone cannot settle the direction of benefit.

## Do the responses account for every trial?

The methods define each percentage using the same denominator for a given stimulus type. A child presses the correct button, presses the wrong one, or gives no response. With the same participants and weights, these percentages should add to 100 even after averaging. Differences in change should therefore add to zero in either subtraction order. Rounding three numbers to one decimal place allows at most 0.15 percentage points of error.

| Stimulus and condition | Wrong | Missed | Correct | Sum | Expected |
|---|---:|---:|---:|---:|---:|
| Target, controls | 17.1 | 2.1 | 80.8 | 100.0 | 100 |
| Target, placebo | 25.3 | 9.5 | 65.6 | **100.4** | 100 |
| Target, medication | 18.8 | 13.0 | 67.4 | **99.2** | 100 |
| Standard, controls | 3.9 | 1.9 | 97.1 | **102.9** | 100 |
| Standard, placebo | 2.9 | 7.8 | 89.5 | **100.2** | 100 |
| Standard, medication | 1.9 | 8.1 | 90.1 | 100.1 | 100 |
| Target, difference in changes | 6.7 | −6.7 | −3.2 | **−3.2** | 0 |
| Standard, difference in changes | 0.9 | −0.8 | 0.2 | **0.3** | 0 |

Six sums exceed the rounding allowance. In the target comparison the two error changes cancel, implying a zero change in accuracy under the stated definitions. The table gives −3.2 points. Different exclusions, response coding, denominators or transcription errors could explain this. The underlying counts and analysis rules would resolve it. The sums do not identify which entries need correction or show that images were manipulated.

## What survives in the imaging results?

* **Methylphenidate.** Right frontal channel 10 gives t(21) = 3.266, p = .00369 against placebo. The behavioral arithmetic does not enter this test.
* **Atomoxetine.** [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t003) reports p = .898, .692 and 1.000 for reaction time, wrong responses and omissions in 15 children. [Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t006) shows frontal channel 10 at p = .00132 and angular gyrus channel 22 at p = .02794. Both pass the specified .05 threshold. A separate sensitivity check correcting across two channels leaves only the frontal result. This stricter check was our choice.

## How close to healthy controls after medication?

All four reports show a frontal oxygenation change relative to placebo at nominal .05. A separate question is whether post-dose values are close enough to healthy controls to call them equivalent. For each right channel 10 comparison we calculated the smallest symmetric margin that would contain the entire 90% confidence interval. A two one-sided tests procedure at .05 requires a prespecified margin wider than that bound.

| Task and drug | Children per group | Control minus treated, mM·mm | 90% interval | Required margin in control SDs |
|---|---:|---:|---:|---:|
| [Go/no-go, methylphenidate](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/#t0010) | 16 | −.002 | −.0424 to .0384 | >.573 |
| [Go/no-go, atomoxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/#t0010) | 16 | .021 | −.0232 to .0652 | >.786 |
| [Oddball, methylphenidate](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#t003) | 22 | .012 | −.0167 to .0407 | >.678 |
| [Oddball, atomoxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#t004) | 15 | −.009 | −.0519 to .0339 | >.927 |

For illustration, none establishes equivalence within half a control SD. This benchmark has no established clinical meaning here. These are sensitivity estimates using rounded independent-group summaries, with the observed control SD as a descriptive scale. The standard error is √((SD₁² + SD₂²)/n) with 2n−2 degrees of freedom. The intervals include zero, so a return to the control mean remains plausible. Individual recovery and everyday symptoms cannot be inferred.

## Reproduction

[16 drug comparisons](oddball_tests.csv) · [Eight response sums](oddball_rates.csv) · [Four intervals](frontal_margins.csv) · [Code](oddball.py)

Save the two PMC HTML articles as PMC4478959.html and PMC4478726.html in one folder. Run `python oddball.py /path/to/folder` with Beautiful Soup 4 and SciPy installed, then `python -m unittest test_oddball`. The script uses the published t values with n−1 degrees of freedom for within-child tests and reads the go/no-go summaries from [the prior audit](crossover_tests.csv). The calculations check aggregate reporting. They cannot authenticate the original optical recordings.
