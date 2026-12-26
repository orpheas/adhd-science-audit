# Who served as controls in the ADHD medication imaging review?

[Trial registration · When did researchers choose the frontal measurement?](CHANNEL_REGISTRY.md)

[Oddball trials · Do the behavioral findings hold up?](ODDBALL.md)

[Three go/no-go trials · Did task performance change alongside the brain signal?](CROSSOVER.md)

**Both groups described as medication-naïve ADHD controls in Poliakova et al. (2023) were described as healthy controls in the original reports.** This changes what the comparison groups can tell us about exposure to medication.

## Recounting all 23 studies

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10078617/#T1) defines MN as medication-naïve with ADHD. Its rows add to 436 ADHD study participants plus 209 comparison participants. The review assigns 32 of those comparators to ADHD. Reclassifying just those two groups changes the breakdown as follows.

| Category | Review | After checking the two groups |
|---|---:|---:|
| ADHD including any ADHD controls | 468 | 436 |
| Typically developing controls | 177 | 209 |
| Total across reports | 645 | 645 |
| Separate control groups classified as medication-naïve ADHD | 2 of 12 | 0 of 12 |

These are summed study counts. We did not deduplicate individuals across papers or independently verify every other control group. The finding concerns separate comparison groups. Children with ADHD also received placebo in crossover experiments, and some studies enrolled medication-naïve children in their treatment arms.

## Tracing the original studies

We matched [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10078617/#T2) to primary reports by drug, task and both sample sizes. The three Nagashima year suffixes in the tables point to different papers in the review’s bibliography.

| Review row | Drug and task | ADHD / controls | Matching source in bibliography |
|---|---|---:|---|
| Monden 2012b | Methylphenidate, go/no-go | 16 / 16 | [2012b](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/) |
| Nagashima 2014a | Atomoxetine, go/no-go | 16 / 16 | [2014b](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/) |
| Nagashima 2014b | Methylphenidate, oddball | 22 / 22 | [2014c](https://pubmed.ncbi.nlm.nih.gov/26157971/) |
| Nagashima 2014c | Atomoxetine, oddball | 15 / 15 | [2014a](https://pubmed.ncbi.nlm.nih.gov/26157979/) |

All four abstracts describe matched normal or healthy controls. Receiving no study drug does not imply an ADHD diagnosis. In the first two studies the ADHD participants completed drug and placebo visits while the matched group provided a separate comparison. The review’s participant counts therefore cannot support a claim that two studies compared treated children with separate medication-naïve ADHD groups. This correction leaves the original crossover contrasts intact.

## How the review describes treatment effects

* **Guanfacine.** The review notes a negative primary result and an unexpected increase in the right angular gyrus. [Ikeda et al., Tables 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790846/#T4) explicitly report that the exploratory finding failed their multiple-channel correction. The reported p = .031 was uncorrected. The review’s account of the increase omits this qualification.
* **Methylphenidate and genotype.** The review repeats Li’s distinction between a significant increase in one genotype group and no significant increase in the other. The [underlying changes](TASK_IMAGING.md) are similar. The two within-group tests do not establish that the groups responded differently.
* **Methylphenidate and facial expressions.** The review lists Kobayashi’s task. Its inclusion provides no independent replication of the [drug versus placebo contrast](FNIRS_THRESHOLDS.md).

## Grazioli et al. (2021) · How many children contributed paired scans?

The review correctly lists 24 children with ADHD and 25 typical controls. The original study assessed the controls at baseline only. [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8623097/#children-08-01008-t002) reports four nonsignificant within-ADHD tests after one month of methylphenidate. The number of usable pairs per region is unclear.

| Region | Reported signed rank | Reported p | Exact p if 24 usable pairs | Nonzero pairs matching printed p |
|---|---:|---:|---:|---:|
| Right prefrontal | 64 | .850 | .0126 | No exact match |
| Right frontal | 60 | .670 | .0087 | 14 |
| Left prefrontal | 91 | .252 | .0951 | 16 |
| Left frontal | 62 | .273 | .0105 | 13 |

We enumerated the two-sided Wilcoxon signed-rank distribution for each possible count through 24 assuming no tied absolute differences and dropping zeros. The matching counts are possibilities only. Ties, asymptotic tests, missing visits and signal exclusions could change them. **The 24-pair column is hypothetical.** The published rank sums do not justify substituting those p values or claiming a treatment effect. Region-specific paired counts and the test settings would resolve the ambiguity.

## Reproduction

[All 23 rows](medication_review.csv) · [Signed-rank calculations](grazioli_pairs.csv) · [Script](medication_review.py)

Run `python medication_review.py` with version 1 PMC XML in `cache/PMC<number>/PMC<number>.1.xml` for 10078617 and 8623097. The script joins the review tables and bibliography to the four manually verified primary study records above. Run `python -m unittest test_medication_review` offline. This audit checks reporting and interpretation. It cannot authenticate scans or establish misconduct.
