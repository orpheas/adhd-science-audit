The ranking uses the [Europe PMC citation snapshot](impact.csv) for 10,555 papers from 1971–2019 identified in a selected reference network. This review follows ranks 1–100 without skipping inaccessible papers. Citation counts range from 463 to 3,811. This is a historical sample. It excludes later research and papers outside the reference network.

**Coverage matters.** We checked selected original full-text methods, results or tables for 31 papers and original abstracts for 68. Rank 15 has only an indirect review through its citing literature. The [first fourteen reports](TOP_CITED.md) and the 86 below separate reported findings from interpretation, sensitivity checks and open questions. Abstract-based judgments cannot establish that an omitted method was absent from the paper. We did not reanalyze raw scans, participant files or genotype data.

[One later citation for every rank](CITATION_REVIEW.md) was checked across 79 papers. Six statements differ from their sources. The most consequential change a prevalence difference into an absolute estimate, broaden a screening recommendation, change the ages in a medication follow-up or count outcomes as studies. These are issues in later citations.

## Findings that change how the papers should be used

* [Rank 20](#rank-20) reports a negative interaction between age and sample sex composition. Three approximate fits give the opposite sign. [Rank 22](#rank-22) shows how the medication comparison changes between direct trials and network estimates. See the [source tables and calculations](COMPARISONS.md).
* [Rank 46](#rank-46) reports a 62% decrease in medication use. That figure describes those initially over the threshold. The net relative decline was 48.6%.
* [Rank 48](#rank-48) reports negative symptom correlations. Under the published inattention scoring and signed connectivity estimates, the pooled sign must be positive. See the [additional statistical and figure checks](HUNDRED_SENSITIVITY.md).
* [Rank 78](#rank-78) reports different behavioral responses to medication in two groups. The direct behavioral interactions were nonsignificant. A separate imaging interaction holds up.
* [Rank 47](#rank-47) has four age-specific intervals that disagree with the nominal significance of the corresponding p-values in PMC. The archived table has clear formatting problems. Do not silently substitute reconstructed signs.
* [Rank 83](#rank-83) counts 55 favorable results among 76 outcomes. Only about 29 outcomes measured improvement against an untreated comparison group. Other favorable results include stability.
* [Rank 39](#rank-39) and [rank 8](TOP_CITED.md#rank-8) use different definitions of success in the same trial. The secondary analysis found a combined-treatment advantage on a threshold outcome. The primary symptom comparison did not show a significant advantage over medication management.
* [Rank 6](TOP_CITED.md#rank-6) and [rank 10](TOP_CITED.md#rank-10) have later citations that change the meaning of the original results. These concerns apply to the citing statements.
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

[Source scope for each rank](hundred_sources.csv) · [Calculations for ranks 15–100](hundred_checks.csv) · [First fourteen calculations](top_cited_checks.csv) · [MRI checks](hundred_mri.csv) · [Citation locations](hundred_trace.csv)

The citation locator found 5,565 paper–paragraph links in 1,457 sampled articles. Each row represents one ranked PMID in one body paragraph, counted once even if cited repeatedly there. Paragraph numbering starts at one in the archived XML. This is an automated locator. Only selected passages received manual interpretation. A match does not establish endorsement or replication. The same study may underlie several papers, as with MTA reports 8, 39, 46 and 74 and the US calibration used in 3, 4, 32 and 76.

Seven records had indexed notices in the initial screen. The relevant ranks are 6, 16, 23, 29, 47, 49 and 90. The scope of those corrections was not verified from the complete correction texts. An indexed correction alone does not establish an invalid result or misconduct.

Run `python hundred.py` to rebuild this index from the frozen files and `python -m unittest test_hundred` to verify its coverage. Re-extracting MRI cells and citation links with `python hundred_checks.py` and `python hundred_trace.py` also requires the original PMC cache. Aggregate check inputs are transcribed in code except where extracted from tables. The [review judgments](hundred_reviews.txt) are keyed to this frozen rank order.
