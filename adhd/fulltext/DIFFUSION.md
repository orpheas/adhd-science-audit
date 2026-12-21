# Four diffusion MRI studies of ADHD

**The strength of the white matter evidence depends on which comparisons are counted together.** Hamilton’s two highlighted differences do not survive either of two nine-tract corrections. Onnink’s two pooled cognitive associations survive a 44-test correction, but their specificity to one diagnostic group remains uncertain.

These targeted reviews use archived manuscripts and summary statistics. Fractional anisotropy (FA) describes how directional diffusion is. Mean diffusivity (MD) measures its average magnitude. Neither quantity alone identifies a biological cause. We checked reported motion handling and statistical claims. We did not inspect individual scans, measure remaining motion or rerun voxel analyses. No finding here establishes manipulation.

## [Hamilton et al. · Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2819371/#T2)

**Treat both tract findings as exploratory.** The authors used .05 per tract in 17 ADHD participants and 16 controls. The corticospinal tract (p = .020) and superior longitudinal fasciculus (.017) were the only two of nine FA comparisons below .05. Treating the nine as one family gives a Bonferroni threshold of .00556. Benjamini–Hochberg at 5% also retains zero. Both corrections are our sensitivity checks. This weakens confidence in anatomical specificity without ruling out either effect. The authors registered diffusion images to correct minor head movement.

## [Lawrence et al. · Methods and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3633105/#T2)

**The sibling evidence uses a different threshold.** The paper used rigid registration for motion and reported a false discovery rate threshold of .006 for primary comparisons. It explicitly used raw .05 for sibling follow-ups. Applying .006 to both sets as a sensitivity check gives the following results at printed precision.

| MD contrast with controls | Anterior thalamic radiation | Forceps minor | Superior longitudinal fasciculus |
|---|---:|---:|---:|
| ADHD | <.001 | .004 | .006 |
| Unaffected siblings | <.001 | .04 | .04 |

Only the anterior thalamic radiation clears .006 in siblings. The authors also report that the forceps minor comparison moved to .07 after excluding five siblings with comorbidities. We used the stated cutoff without reconstructing the full false discovery rate calculation. The .006 entry is on the boundary.

## [Onnink et al. · Table 3 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4515357/#T3)

**Two pooled results survive. Group differences remain uncertain.** The paper describes motion artifact correction and adjustment for age, gender and scan protocol. Across six FA clusters and five MD clusters times four cognitive measures, two partial correlations survive .05/44. Both use 190 people. With three covariates, the two-sided t test has 185 degrees of freedom.

| Association | Pooled r | Recalculated p | Bonferroni p | ADHD vs control r | Approximate p for difference |
|---|---:|---:|---:|---|---:|
| FA cluster 4 and inhibition errors | −.265 | .000247 | .0109 | −.179 vs −.288 | .442 |
| MD cluster 1 and delay discounting | .242 | .000847 | .0373 | .283 vs .032 | .085 |

The text gives .0001 for the first association. That discrepancy leaves the correction decision unchanged. For the last column we compared independent Fisher-transformed partial correlations with variance 1/(n−6) per group, assuming the same three covariates and Table 3 sample sizes (90/100 and 88/102). These exploratory tests do not establish equal effects. A significant association in only one subgroup is insufficient evidence of a difference between groups. The pooled analysis used clusters selected for group differences and did not list diagnosis as a covariate.

## [Nagel et al. · Motion and symptom analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC3150529/)

**The motion comparison leaves substantial uncertainty.** The authors corrected small movements and excluded two children per group for movement exceeding 2 mm RMS in at least three run registrations. Assuming an independent pooled t test for the remaining 20 and 16 children, t = −1.35 gives p = .186, consistent with .19. Inverting the noncentral t distribution gives a standardized difference of −0.45 with 95% interval −1.12 to 0.22 in the reported test direction. This cannot establish equivalent movement or prove that motion explains the results.

The authors used simulation-based cluster thresholds and separate Bonferroni thresholds for follow-up tests. They report that no unique symptom association survived correction when inattention and hyperactivity entered together. That limits symptom-specific interpretations while leaving the separate group contrasts open.

Run `python diffusion.py` and `python -m unittest test_diffusion` here with SciPy. Inputs are manually transcribed. The four papers had 68–138 citations in the frozen repository snapshot.
