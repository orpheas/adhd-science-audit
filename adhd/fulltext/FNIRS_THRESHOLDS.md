# Does the medication effect clear the study’s own cutoff?

**The direct methylphenidate versus placebo comparison narrowly misses the stated threshold.** The same brain region still shows a response to angry faces after medication relative to baseline. These two comparisons answer different questions.

## Kobayashi et al. (2020) · Angry faces and left occipital activation

[Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7201297/#f3) highlights left channel 18 in both the post-medication map (panel b) and the drug versus placebo map (panel c). [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7201297/#t004) marks both as significant. The authors specify two-sided one-sample tests on 19 children and divide .05 by an effective number of comparisons, called Meff, for each contrast.

| Left channel 18 | t(18) | Meff | Raw p | Required raw p below | Equivalent adjusted p |
|---|---:|---:|---:|---:|---:|
| Face response after medication vs baseline | 3.30 | 12.15 | .003981 | .004115 | .04837 |
| Change on medication vs change on placebo | 3.28 | 12.20 | .004161 | .004098 | .05076 |

The second row compares pre-to-post changes on the two treatment days. It is the relevant test for attributing the difference to medication. Both raw probabilities round to .004, the number printed for each. Applying the cutoff to that rounded number could explain the discrepancy. The paper does not establish how the decision was made.

**Rounding check.** Allowing t from 3.275 to 3.285 and Meff from 12.195 to 12.205 gives adjusted p from .05019 to .05135. Even the most favorable combination misses .05 under ordinary rounding. For the post-medication response the corresponding range is .04782 to .04893. In the 13-child subgroup without comorbid autism, the authors themselves report that the direct comparison did not survive correction.

Of the [17 starred rows in Tables 3–6](kobayashi_thresholds.csv), 11 pass throughout their rounding intervals, five miss throughout and one is sensitive to rounding. The five misses are right channel 4 before medication, right channel 13 after medication and right channel 8 after placebo for happy faces, plus right channel 19 after medication and left channel 18 in the direct comparison for angry faces. The ambiguous row is the deoxygenated signal at right channel 19 after medication in Table 6.

We used the authors’ stated rule, counting the adjustment once. The threshold crossing is small. It weakens the claim of a statistically established drug-specific effect in this task. It does not show that the effect is absent or address clinical symptom improvement. The unrounded test output and decision code would resolve the discrepancy.

## Wang et al. (2020) · Symptom correlations

All five printed probabilities in [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7064804/#f5) and [Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7064804/#f6) match ordinary two-sided Pearson tests on 30 children with ADHD. The methods say that age, sex and years of education were removed by regression.

If both variables were adjusted for all three covariates, a standard partial correlation uses 25 degrees of freedom instead of 28. For Figure 5b, r = −.38 then gives p = .0506 instead of .0383. Its printed precision allows p from .0474 to .0539, so the exact decision remains open. The other four remain below .05 throughout. This check depends on which variables were residualized and does not correct across outcomes. [Five calculations](wang_thresholds.csv)

## Sutoko et al. (2020) · When did connectivity differ?

[Figure 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC7005005/#F8) marks individual times when two groups of 21 children differed. A 12-second window shifts by 0.1 second, so neighboring windows share 119 of 120 samples. Multiple nearby marks provide limited independent evidence.

The largest absolute between-group z reported in the passage is 3.18, giving an approximate two-sided p of .00147. As a sensitivity check, a Bonferroni correction across 40 time points gives .0589. Even allowing z up to 3.185 gives .0579. Forty is an illustrative family size chosen for this audit. It is neither an estimate of independent windows nor a reported test count. A time-cluster permutation test using participant-level data could better account for overlap. This check concerns specific times and leaves the broader within-sample differences between connectivity states untested. [Reported ranges and sensitivity](sutoko_thresholds.csv)

## Reproduction

Run [fnirs_thresholds.py](fnirs_thresholds.py) with SciPy and the [Kobayashi XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7201297.1/PMC7201297.1.xml) at `cache/PMC7201297/PMC7201297.1.xml`. The script reads the tables and uses manually transcribed Meff values, figure labels and z ranges. Run `python -m unittest test_fnirs_thresholds` offline. Published summaries cannot authenticate raw images or establish misconduct.
