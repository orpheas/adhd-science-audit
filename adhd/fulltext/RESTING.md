# Five resting-state fMRI reviews

**One network diagram shows exploratory connections only. One classifier accuracy conflicts with its component rates.** A separate demographic p-value changes sides of .05 on recalculation. That change supports the paper’s written description of the groups.

We targeted five accessible papers with 87–341 citations in the repository snapshot. These are checks of published summaries, without individual predictions, scans or independent reprocessing. None establishes image manipulation. The subtype and connectivity-density studies both use ADHD-200 data and may share participants.

## [Fair et al. · Default network, Figures 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2997893/)

**Figure 2 does not establish individual connections.** The 12 regions allow 66 distinct undirected pairs. The authors report that no connection passed their false discovery rate correction and explicitly display uncorrected p < .05 results. The separate voxel analysis in Figure 1 passed correction. The two figures answer different questions.

Table 1 gives movement of 0.38 ± 0.27 versus 0.50 ± 0.43 in 23 children per group. A pooled two-sided t test gives p = .263. Allowing half a unit in the last displayed digit gives .220–.311, compatible with the printed .29. This does not establish equivalent motion.

## [Fair et al. · Subtype prediction, Table 3 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563110/#T3)

**Check the 77.0% figure before reuse.** The paper compares 52 participants per subtype with 52 controls using leave-one-out prediction. Assuming one decision per person, we took the nearest integer counts implied by sensitivity and specificity. These are estimates from summaries.

| Motion procedure | ADHD subtype | Correct ADHD | Correct controls | Implied accuracy | Printed |
|---|---|---:|---:|---:|---:|
| 5 | Combined | 39 | 40 | 75.96% | 77.0% |
| 5 | Inattentive | 41 | 43 | 80.77% | 80.8% |
| 8 | Combined | 32 | 34 | 63.46% | 63.4% |
| 8 | Inattentive | 39 | 43 | 78.85% | 78.8% |
| 10 | Combined | 38 | 36 | 71.15% | 71.2% |
| 10 | Inattentive | 41 | 45 | 82.69% | 82.7% |

For the first row, 75% sensitivity and 76.9% specificity imply 79/104. The printed accuracy exceeds both rates. Ordinary rounding cannot explain this. Request the predictions and averaging rule. In the other rows all rate discrepancies are below 0.062 percentage points, including slight departures from nearest rounding. Combined-subtype performance varies by about 12.5 points across procedures using reconstructed counts. These are internal comparisons, without a test of paired differences.

## [Hulvershorn et al. · Amygdala connectivity, Table 1 and subgroup methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3961844/#T1)

**Two reporting issues need clarification.** Motion exclusions reconcile for ADHD (85 − 17 − 5 = 63) and controls (26 − 7 = 19). But 18 high and 20 low emotional lability participants leave only 25 of the 63 outside the subgroups. The methods describe 26 pseudorandom exclusions. Confirm which pool was used. This discrepancy concerns the secondary analysis.

The sex comparison reports F(2,54) = 0.99 with p = .038. The F distribution gives **.378**. A separate Pearson test of the male/female counts (16/2, 14/6, 15/4) gives .362. Both support the narrative of no significant sex difference. The imaging associations are separate tests.

## [Tomasi and Volkow · Connectivity density, Tables 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#T1)

**The 551-person analysis reconciles.** Eight high-motion exclusions left 247 of 255 ADHD participants. Twelve medication-related exclusions left 304 of 316 controls. The reported exclusions imply 197/247 boys (79.8%) versus 162/304 (53.3%). The authors included gender, age and mean displacement in their model. The imbalance alone cannot establish residual bias. Motion-related exclusions differed by group.

**The medication analysis requires separate verification.** [Figure 5 and the text](IMAGING_RECHECK.md) disagree on medication counts and a cerebellar comparison. The short-range results do not demonstrate normalization with medication.

## [Kucyi et al. · Cerebellar connectivity, Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC4562390/#T1)

**Small discrepancy with no .05 decision change.** Motion averaged 0.091 ± 0.073 and 0.066 ± 0.063 mm in groups of 23. Independent pooled and Welch tests both give p ≈ .220 versus .25 reported. Testing all 16 rounding corners gives approximately .199–.243. Clarify the exact inputs or test. The authors report a map correlation of .99 after adding motion to the model. We did not independently verify those maps.

Run `python resting.py` and `python -m unittest test_resting` with SciPy. Inputs were manually transcribed from the linked PMC manuscripts. Rounding checks vary each mean and standard deviation by half the final printed unit.
