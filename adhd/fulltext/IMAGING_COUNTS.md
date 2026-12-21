# How many independent samples support six imaging reviews?

**One review counts 24 controls twice in its participant total. Two structural MRI reviews share four primary papers.** These findings affect how readers count the evidence. Neither establishes that the authors duplicated scans or that the statistical maps would change after accounting for dependence.

We checked six reviews with 45–794 citations in the repository snapshot. Four tables yielded 103 sample or contrast entries. For the other two reviews we compared the reported experiments and methods. A participant can contribute to several contrasts. A single article can also report separate samples.

## [McGrath and Stoodley · ADHD and dyslexia, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/#Tab1)

**The 763 controls in the abstract include at least 24 repeat entries.** The 24 ADHD comparison rows from 22 papers sum to 898 cases and 763 controls. Reference 84 lists 33 untreated and 20 treated ADHD participants, each compared with 24 controls. The [primary report by Villemonteix et al.](https://pubmed.ncbi.nlm.nih.gov/25934396/) describes one group of 24 controls and 77 people in total. The two rows therefore represent 101 entries from 77 people.

Removing just that repeat leaves **at most 739 distinct controls and 1,637 people** across these ADHD rows. Other overlap remains possible. The authors screened for overlapping samples and used an option limiting the contribution of any one experiment. The [supplement check](IMAGING_INPUTS.md) found two separate coordinate blocks. Both were excluded from a sensitivity analysis that retained the right caudate peak.

The right caudate overlap between ADHD and dyslexia emerged only with the authors’ more lenient post hoc input threshold (.005 versus .001). They described it as hypothesis-generating. The conjunction itself had a separate false discovery rate correction.

## [Ellison-Wright et al. · Structural MRI, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2453122/#T1)

**Seven comparisons from six papers reconcile.** One twin paper supplied two separate groups. The totals of 114 cases and 143 comparisons reproduce for gray matter decreases. Eligibility included high symptom scores alongside clinical diagnoses. The authors describe the coordinate analysis as unweighted by sample size.

Four primary papers also appear in McGrath and Stoodley. The matching PubMed IDs and group sizes establish shared source material across reviews.

| Primary report | Earlier reference | Later reference | Cases | Controls |
|---|---:|---:|---:|---:|
| [Brieber](https://pubmed.ncbi.nlm.nih.gov/18093031/) | 15 | 67 | 15 | 15 |
| [Carmona](https://pubmed.ncbi.nlm.nih.gov/16129560/) | 16 | 68 | 25 | 25 |
| [McAlonan](https://pubmed.ncbi.nlm.nih.gov/17291727/) | 17 | 77 | 28 | 31 |
| [Overmeyer](https://pubmed.ncbi.nlm.nih.gov/11722157/) | 18 | 80 | 18 | 16 |

Together they account for 173 of 257 entries (67%) in the earlier review. This fraction describes sample counts only. It does not measure influence on the map or prove identical preprocessing.

## [Rubia et al. · Stimulants, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4183380/#t0020)

**The 212 figure is a sum across 14 datasets from 10 references.** Four references contribute a second contrast with the same sample size. They cover attention and reward (13), successful and failed stopping (12 and 19 in two papers), and positive and negative emotional conditions (15). Counting one entry per publication gives 153, a descriptive subtotal that can still contain overlapping participants.

The authors explicitly describe combining maps from overlapping samples and report that the main pattern persisted. That sensitivity check matters. The study also reports that the inferior frontal cluster survived 10 of 14 leave-one-dataset-out runs and the anterior cingulate cluster survived 11. Neither count is a set of independent replications.

## [Cortese et al. · 55 fMRI studies, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879048/#T1)

**The authors label the total approximate.** Counting both task-specific sample sizes for Smith (44) gives 58 entries across 55 references, totaling 825 ADHD and 896 comparison entries. The authors report 741 and 801 after removing complete overlap, leaving partial overlap possible. The difference of 179 entries is a reconciliation gap between counting methods. We cannot identify unique individuals from the table. The authors also describe filtering nearby peaks from multiple contrasts of the same task.

## [Samea et al. · 96 studies, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7966818/#T1)

**One directional count conflicts with the methods.** The 92 task fMRI, six resting fMRI and 32 structural experiments sum to 130. The paper describes 1,914 unique participants. Archived Table 1 row 6 lists only one experiment for ADHD greater than control across functional MRI, despite 38 for task fMRI alone in row 9 and a stated minimum of 17. If the two directions partition the 98 functional experiments, subtracting 57 would give 41. This is a possible explanation, not a verified correction. The [journal supplement check](IMAGING_INPUTS.md) found 43 functional rows in this direction and two sample-size discrepancies. The exact experiment count remains unresolved.

The overall result remains nonsignificant under both reported methods (.170 and .129). For inhibitory control in the control-greater direction, .040 and .052 fall on opposite sides of .05. This limits confidence in the narrower finding.

## [Noordermeer et al. · Conduct and oppositional disorders, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4762933/#Tab3)

**The authors appropriately withheld a pooled result.** Four of five reports on executive tasks without a strong emotional component used largely overlapping samples. The authors judged the pool insufficient for their five-independent-sample minimum and presented a narrative review. This is a comparison involving ADHD and related diagnoses. It should not be counted as a standalone ADHD imaging replication.

## Reproduce the counts

Run `python imaging_counts.py` and `python -m unittest test_imaging_counts` with the [extracted ledger](imaging_counts.csv). Blank control cells for Rubia indicate within-ADHD contrasts. References are numbered within each review. With the original PMC XML cache, `python imaging_counts.py --extract` rebuilds the ledger. We checked the shared control group against the primary abstract and matched structural references by PMID and sample size. No participant-level records or meta-analytic maps were reanalyzed.
