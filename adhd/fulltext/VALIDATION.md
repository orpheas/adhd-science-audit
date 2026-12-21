# Can ADHD imaging models classify new patients?

[Four additional classification reviews and a repeat-scan sensitivity check](IMAGING_METRICS.md)
[Follow-up using public scan data and fold arithmetic](VOXELS.md)
## Firouzi et al. (2024) · Potential train/test overlap

**The published split lists raise a material question about the reported 97.23% baseline accuracy.** In the unbalanced ADHD versus typical development task, [Table 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11489689/#Tab8) reports zero baseline leakage. The authors acknowledge overlap in augmented data and say they removed second scans from the test set in each fold. That step alone leaves first scans in testing whose paired second scans appear in other folds.

We read [supplementary Tables S1–S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11489689.1/41598_2024_74282_MOESM1_ESM.docx). S1 lists 176 distinct people and 265 scans. Treating Scan 1 and 2 as scan indices, we held out each listed fold, retained its Scan 1 entries and checked for the same subject number anywhere in the other four folds. All diagnosis codes agreed with S1.

| Supplement and task | Baseline accuracy, Table 8 | Test entries with a matching subject in other folds | After excluding ambiguous subjects |
|---|---:|---:|---:|
| S2 balanced | 95.34% | 45/134 | 43/132 |
| S3 unbalanced | 97.23% | 70/174 | 69/173 |
| S4 ADHD subtypes | 98.18% | 47/107 | 43/103 |
| S5 three classes | 99.05% | 70/174 | 69/173 |

These are entry counts across folds. Tasks reuse participants and must not be added together. S3 and S5 each list 175 distinct subject numbers. S4 repeats two subject/scan pairs across folds. The last column removes anyone with a duplicated pair or a scan absent from their S1 listing. For S3, overlap occurs in every fold, with 13, 11, 14, 18 and 14 affected first scans before exclusions.

**What would resolve this?** The actual training lists after preprocessing, or a rerun assigning each person to one fold before generating segments. If both scans of every test participant were excluded from training, the inferred overlap would disappear for S3. Supplement transcription errors or additional filtering could change the result. The paper describes scan counts in the captions, so the scan-index interpretation also needs confirmation. We cannot infer the actual leakage rate or corrected accuracy from these lists.

[Aggregate fold results](imaging_folds.csv) · [Reconstruction](imaging_folds.py) requires python-docx. Only aggregate counts are exported. The final CSV column counts identical subject/scan pairs in the full held-out fold that also occur elsewhere, before excluding Scan 2.

## Zhang et al. (2020) · Participant counts need reconciliation

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7517519/#entropy-22-00893-t001) reports 422 ADHD and 597 control participants, consistent with the abstract's 1,019. The five site rows instead sum to 367 and 430, or **797 total**. KKI also lists 10 female and 15 male ADHD participants beside a total of 35. The site totals themselves therefore need confirmation.

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7517519/#entropy-22-00893-t002) reports 60.4%, 65.2%, 64.4%, 77.7% and 75.3% for NYU, Peking, OHSU, KKI and NeuroIMAGE. Their unweighted average is **68.6%**, as reported. Weighting by printed site totals of 262, 245, 113, 104 and 73 gives **66.1%**. That is a sensitivity calculation, not a corrected result. The study held out entire sites. Equal weighting answers a different question from pooling all patients.

## Zhang-James et al. (2021) · Held-out structural MRI

[The MRI-only age-specific models](https://pmc.ncbi.nlm.nih.gov/articles/PMC7851168/) achieved test AUC 0.64 in children (95% CI 0.58–0.69) and 0.56 in adults (0.49–0.62). The adult interval includes chance discrimination. The study separated training, validation and test samples. AUC measures ranking, whereas accuracy counts correct decisions at a threshold. These studies used different populations and methods. None independently validates the Amen SPECT classifier.

## Amen et al. (2021) · Could missing observations explain the discrepancies?

The [original check](SPECT.md) assumed 129 controls and 1,006 ADHD cases. We varied both counts from two up to those limits across 128,640 pairs per model, keeping the printed group summaries and their rounding intervals. The pooled-variance model reproduces 0/40 F values at full size and at most 38/40 with any common pair. The unequal-variance Welch model reproduces 1/40 at full size and at most 32/40 across the grid.

With all 1,006 cases, **57 controls** makes 38 rows compatible under the pooled model. Both thalamus rows still disagree. Across the unrestricted search 1,405 pairs tie at 38. This exploratory fit cannot identify the actual sample size. Region-specific denominators, adjustments or a different analysis may explain the pattern. [Reproduce the grid](spect_sensitivity.py).

## Public archive check

[ADHD-200 BIDS inventory](adhd200_inventory.csv) covers seven directories representing the five sites. The [inventory script](adhd200_inventory.py) queries public FCP-INDI object listings. Across 1,886 resting fMRI and T1 objects no two shared both ETag and size. ETags are storage metadata. Recompression, preprocessing or altered headers can hide common content. We did not compare voxel data. The NYU archive contains 437 resting runs in 257 folders, including 180 with multiple runs. A folder, scan and independent participant are different counting units. This release cannot establish the exact historical analysis samples.

Europe PMC returned no linked correction or retraction in the comment/correction fields for PMIDs 39424632, 33286662, 33526765 and 34899414 at review. This metadata check does not exclude later updates.
