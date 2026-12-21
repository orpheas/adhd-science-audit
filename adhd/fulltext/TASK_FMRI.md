# Seven task fMRI papers on ADHD

**Medication effects depend on the comparison.** Liddle’s reported interaction reproduces. Posner’s direct on/off comparisons did not detect a change, although a separate exploratory analysis supported normalization. Peterson reported improved symptoms alongside an inconclusive Stroop performance change. These studies used different tasks and samples, so we did not pool them.

We selected seven archived reports with 109–240 citations each in the repository snapshot. These are targeted consistency checks of published statistics and descriptions of the authors’ analyses. We did not inspect raw scans, reconstruct activation maps or verify individual outcomes. Reporting discrepancies can arise during transcription or manuscript conversion and do not establish misconduct.

## Medication and performance

### [Posner et al. · Faces and amygdala connectivity](https://pmc.ncbi.nlm.nih.gov/articles/PMC3155780/)

**Direct evidence for normalization is limited.** Fifteen adolescents with ADHD were scanned on and off stimulants alongside 15 controls. The paper reports a right amygdala activation difference between unmedicated participants and controls, but no significant direct medication comparison for activation or the two connectivity measures. Losing a significant difference from controls does not establish a treatment effect. The authors also report a separate post hoc Kolmogorov–Smirnov test (p = .04) supporting a pattern of normalization.

For the unmedicated versus control connectivity comparison, F(1,27) = 6.5 implies p = .0168 versus .01 printed. Both are below .05 before any further adjustment. F(1,27) = 3.1 gives .0896, consistent with .09 for the task modulation result. Neither statistic tests the direct medication effect.

### [Liddle et al. · Incentives and the default mode network](https://pmc.ncbi.nlm.nih.gov/articles/PMC4754961/)

**The interaction holds up.** Six matched pairs were lost after scan quality exclusions, leaving 18 of 24 pairs. The medication day × diagnosis × motivation interaction F(1,17) = 8.904 gives p = .00833. The off-medication diagnosis × motivation interaction and two follow-up tests (F = 6.904, 6.713, 6.507) give .01764, .01903 and .02067, agreeing at printed precision.

Table 1’s off-medication group tests give p = .04755 for misses and .32439 for inhibition. The borderline misses result is separate from the imaging interaction. Participants with ADHD were known methylphenidate responders and treatment was unblinded. The authors acknowledge that the design cannot isolate direct drug action.

### [Peterson et al. · Stroop task, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3289412/#T2)

**Symptom relief and Stroop performance diverge.** In 16 selected responders, mean ADHD scale scores fell from 41.8 to 19.1 with medication (reported p < .0001). Mean interference scores fell from 143.7 to 129.0 (reported paired comparison p = .27). Individual paired ranks are unavailable. The latter result leaves the magnitude of task benefit uncertain.

The age, social position and IQ statistics in Table 1 are labeled t, yet the printed pairs of degrees of freedom and p-values fit F tests. Reading .45, 5.46 and 10.46 as F gives .507, .026 and .00277. Ordinary pooled tests from rounded summaries and the missing-data footnotes yield squared t values of .54, 5.01 and 10.42. Check the original model and labels. These demographic calculations preserve the .05 decisions.

### [Rubia et al. · Error monitoring](https://pmc.ncbi.nlm.nih.gov/articles/PMC3139835/)

**One set of brain–behavior correlations needs clarification.** In the placebo condition the text describes positive correlations of post-error slowing with superior parietal, occipital and cerebellar activation as r < .4 and p < .05. For 12 boys a two-sided Pearson test requires |r| > .576. Even r = .40 gives p = .198. Verify the inequality, sample and test. The separate correlations above .6 are compatible with significance.

This check concerns an association within the placebo group. It does not adjudicate the randomized, double-blind medication contrast on brain activity. The authors describe behavioral improvements as trends.

## Distraction and emotional processing

### [Fassbender et al. · Reaction times, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4721585/#T2)

**The behavioral summaries cannot all be used as printed.** Both groups have the same addition-task mean latency of 1027.74 ms, which implies t = 0 versus .73 reported. The omission columns are labeled standard deviations. With 13 controls and 12 ADHD participants, pooled tests with 23 degrees of freedom give the following absolute t values.

| Task | Printed | Using SD labels | Assuming standard errors |
|---|---:|---:|---:|
| Matching | 1.71 | 6.19 | 1.77 |
| Addition | 2.21 | 7.89 | 2.26 |
| Visual serial addition | 2.29 | 8.48 | 2.43 |

For matching, the literal SD interpretation changes the .05 decision. Treating the spreads as standard errors narrows the gaps without fully resolving them. Verify units and any transformations before extracting effects. The ventromedial prefrontal correlation with response variability remains plausible (r = .73 in 12 children gives p = .00703). A difference between diagnostic groups would require its own test.

### [Brotman et al. · Neutral faces, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3075433/)

**The overall four-group result is stronger than the ADHD-specific evidence.** The archived fear versus nose-width contrast reads F(3,122) = 4.53, p > .01. The upper tail gives .00477, reversing the printed inequality. The ADHD versus healthy control follow-up is reported at .05. It would miss .00833 in our illustrative Bonferroni check across all six pairs of four groups. The authors used .05 for post hoc comparisons. The overall test alone cannot identify which groups differ.

### [Suskauer et al. · Response variability, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3932630/#T2)

**The threshold changes for the prefrontal follow-up.** The usual whole-brain procedure required 72 voxels at voxel p = .001. The authors used a reduced extent of five voxels to explore prefrontal no-go effects. The extent criterion is 14.4 times smaller. This ratio does not quantify the false-positive rate.

With 25 per group, the two whole-brain rows give nominal two-sided p-values of .000024 and .00439 for go correlations of −.74 and .55, and .0000026 and .03659 for no-go correlations of −.79 and .42. These fit the table’s stars. The calculations do not account for region selection or reproduce the group interactions.

## Reproduction

Run `python task_fmri.py` and `python -m unittest test_task_fmri` here with SciPy. Inputs are hand-transcribed. F checks use printed degrees of freedom, and correlation checks assume independent participants and ordinary two-sided Pearson tests. The standard-error and six-pair analyses are audit sensitivity checks.
