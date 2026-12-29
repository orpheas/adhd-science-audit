The ranking uses the [Europe PMC citation snapshot](impact.csv) for 10,555 papers from 1971–2019 identified in a selected reference network. This review follows ranks 1–100 without skipping inaccessible papers. Citation counts range from 463 to 3,811. This is a historical sample. It excludes later research and papers outside the reference network.

**Full texts only.** We checked selected original methods, results or tables for 51 of 100 ranked papers. The other [49 papers still need complete originals](pending_fulltexts.csv). The [evidence register](fulltext_evidence.csv) lists the original source, section and file fingerprint. Availability of a full article does not mean every analysis was replicated or raw data were available.

**[Four publisher originals](PUBLISHER.md)**. At rank 43 two DAT1 associations fall short of .05 with two-sided tests. The authors disclosed their directional tests. We also checked ranks 15, 27 and 59.

**[Beyond the top 100](EXTENDED.md)**. We located 31 complete articles at ranks 101–250 and checked selected findings in eight. These are counted separately.

**[MTA trial and 2015 primer](MTA_PRIMER.md).** At rank 8 one printed parent rating points against the modeled benefit of combined treatment. At rank 18 the prevalence interval agrees with the original. A later citation changes it.

**[Worldwide prevalence](POLANCZYK.md).** At rank 2 we checked the 102-study selection flow and the 5.29% estimate against Figure 2. Regional results varied by model.

**[Barkley’s inhibition model](BARKLEY.md).** At rank 1, the evidence for differences between groups leaves open whether inhibition problems must come first. We checked the original paper and two later studies.

**[Screening, care and US survey records](SCREENING_SURVEYS.md).** We checked predictive values at rank 4, treatment guidance at rank 68 and the starting cohort of 3,907 children at rank 93 using CDC data.

**[Resting-state imaging](ZANG_ALFF.md).** At rank 6 the 11 reported peaks agree in direction with the published plot. These were exploratory comparisons. The scope of the linked erratum remains unresolved.

**[Prevalence and reaction times](PREVALENCE_TIMING.md).** Rank 28 distinguishes community prevalence from recorded diagnoses. At rank 92 the comparison group matters when interpreting differences in reaction time variability.

**[Training and clinical guidance](TRAINING_AND_GUIDANCE.md).** The three plotted comparisons in the 2002 pilot at rank 62 survive alternative tests. The separate 2005 trial at rank 24 supports a working memory benefit. Evidence for sustained changes in behavior is weaker. Ranks 21 and 34 distinguish treatment endpoints and definitions of persistence.

**[Treatment data checks](TREATMENT_CHECKS.md).** We reconstructed 62 medication rankings from 186 comparisons at rank 22 and checked 159 model statistics from the eight-year follow-up at rank 46. The primary conclusions stand.

**[Family and screening studies](FAMILY_SCREENING.md).** Rank 53 retains a nominal association when restricted to complete families. At rank 71 the adult screener’s AUC was .90 across four score bands and .64 for a four-positive-item cutoff. The scoring rule matters when citing performance.

[Citation checks](CITATION_REVIEW.md) require both the original and the citing article in full. Four selected passages differ from the original in meaning. These discrepancies concern the later papers.

## Findings that change how the papers should be used

* [Rank 20](#rank-20) reports a negative interaction between age and sample sex composition. Three approximate fits give the opposite sign. [Rank 22](#rank-22) shows how the medication comparison changes between direct trials and network estimates. See the [source tables and calculations](COMPARISONS.md).
* [Rank 46](#rank-46) reports a 62% decrease in medication use. That figure describes those initially over the threshold. The net relative decline was 48.6%.
* [Rank 48](#rank-48) reports negative symptom correlations. Under the published inattention scoring and signed connectivity estimates, the pooled sign must be positive. See the [additional statistical and figure checks](HUNDRED_SENSITIVITY.md).
* [Rank 78](#rank-78) reports different behavioral responses to medication in two groups. The direct behavioral interactions were nonsignificant. A separate imaging interaction holds up.
* [Rank 47](#rank-47) cannot exclude small adult differences or modest stimulant effects. [Reanalysis of 21 sites](ENIGMA.md) reproduces the reported site estimates. The article has four age-specific intervals that disagree with the nominal significance of the corresponding p-values in PMC. The archived table has clear formatting problems. Do not silently substitute reconstructed signs.
* [Rank 83](#rank-83) counts 55 favorable results among 76 outcomes. Only about 29 outcomes measured improvement against an untreated comparison group. Other favorable results include stability.
* [Rank 90](#rank-90) has a conflict between plotted and printed directions. The publisher identifies an incorrect-wording correction. Its title cannot settle the signed estimates.

## What we recalculated

**Medication and inhibition, rank 78.** [Vaidya et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC24401/) used planned one-tailed comparisons. The response-controlled behavioral test within ADHD gives p ≈ .053 one-sided or .105 two-sided from t(9) = 1.8. The reported .05 is compatible with rounding. The marginal overall drug test gives p ≈ .095 from F(1,14) = 3.2. The direct group-by-drug behavioral interactions were nonsignificant. A significant comparison in one group and a nonsignificant one in another cannot demonstrate differential response. The separate stimulus-controlled striatal interaction F(1,14) = 9.7 gives p ≈ .0076, consistent with .008. The paper also reports prior stimulant exposure of one to three years in the ADHD group.

**Age-stratified brain volumes, rank 47.** We inspected [all 24 region-by-age entries](hundred_mri.csv) from [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5933934/#T4). Nine have at least one apparent missing decimal and three have reversed limits. These categories overlap. The following four comparisons disagree on whether zero is excluded at the ordinary two-sided .05 level.

| Group and region | Printed p | PMC 95% limits in printed order | Simple unadjusted approximation |
|---|---:|---|---|
| Children, accumbens | .0001 | −.29 to +.10 | −.287 to −.093 |
| Adults, accumbens | .12 | −.23 to −.03 | −.230 to +.030 |
| Adults, thalamus | .28 | −.20 to −.06 | −.200 to +.060 |
| Children, intracranial volume | .003 | +.04 to −.24 | −.235 to −.045 |

The approximation assumes a missing decimal in printed values such as “−019” means −.19. For group sizes a and b we used d ± 1.96 × √(1/a + 1/b + d²/[2(a+b−2)]). This does not reproduce the study’s covariate and site adjustments. Its purpose is to identify plausible typesetting problems. We did not change the original cells or apply the study’s false discovery threshold of .0156 to ordinary 95% intervals. The paper’s headline pattern of small effects in children remains plausible.

**Long-term treatment, rank 83.** With 76 outcome results and nearest-integer percentages, 38%, 22% and 12% uniquely imply 29, 17 and nine outcomes. These sum to the 55 favorable results. The [Figure 5 caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC3520745/#F5) lists study counts for both categories. Repeated outcomes from a study are dependent. A participant-weighted treatment effect cannot be recovered by averaging these categories.

## Audit trail

[Source availability](hundred_sources.csv) · [First five eligible reports](TOP_CITED.md) · [Aggregate checks](hundred_checks.csv) · [Early rank checks](top_cited_checks.csv) · [MRI checks](hundred_mri.csv) · [Review notes](hundred_reviews.txt)

The index preserves citation rank when an original is unavailable. Counts of linked paragraphs measure retrieval only. Earlier abstract screens and citation leads are excluded from these findings. The scope of corrections for ranks 29, 47 and 90 remains unverified.

Rebuild with `python hundred.py` and `python citation_review.py`. Use `python -m unittest discover` to test the published records.
