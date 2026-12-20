# What the public fMRI scans show

[Negative control using random labels and the public scan grids](RANDOM_LABELS.md)
**The first volumes differ across all 520 runs checked. The concern about testing on people represented in training remains.** Those questions are separate. A second scan of the same person can be a valid new acquisition and still compromise a test of generalization to new people.

## Firouzi et al. · Cross-check against the NYU archive

We matched all 176 distinct IDs in [supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11489689.1/41598_2024_74282_MOESM1_ESM.docx) to [public NYU metadata](https://fcp-indi.s3.amazonaws.com/data/Projects/ADHD200/RawDataBIDS/NYU/participants.tsv). All diagnosis labels agreed after grouping metadata by ID. The archive had a corresponding run for 264 of 265 listed scan entries. One listed second run lacked a counterpart in this release. Availability does not imply a scan met the paper's quality criteria.

We repeated the [fold reconstruction](VALIDATION.md) excluding subjects with duplicated subject/scan pairs, inconsistent supplement records or unavailable listed runs. The calculation interprets Scan 1 and 2 as run indices and the other four folds as training data. It removes second scans from testing as described in the article. The baseline accuracy column comes from [Table 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11489689/#Tab8).

| Task | Baseline accuracy | First scans with a second run in another fold |
|---|---:|---:|
| Balanced ADHD vs controls | 95.34% | 42/131 |
| Unbalanced ADHD vs controls | 97.23% | 68/172 |
| ADHD subtypes | 98.18% | 43/103 |
| Three classes | 99.05% | 68/172 |

The same people appear in several tasks. Do not pool rows. For the unbalanced comparison, all 68 candidate pairs have two distinct public first volumes. Their median spatial correlation was 0.981, with 19 above 0.99. This concerns unprocessed anatomy and signal, not the model's derived connectivity features. We cannot tell which runs actually entered training, whether further exclusions occurred, or how much the scores would change. A participant-grouped rerun and final training manifests would resolve the question.

## Do the averages fit the published folds?

We also checked the **original** listed folds, before our additional exclusions. Assuming one binary correct/incorrect outcome per retained Scan 1 entry, a single evaluation and an equally weighted mean of five fold accuracies, we enumerated possible integer error counts. We allowed half a unit in the last printed decimal place and checked both sample and population SDs across folds.

- S3 and S5 have fold sizes 35, 34, 37, 34 and 34. Neither 97.23% nor 99.05% is attainable under these assumptions. For example, one error in S5 gives at least 99.41% mean accuracy and two give at most 98.92%.
- S2 can yield the printed mean but no matching SD under either convention. S4 can reproduce both the mean and population SD.
- Alternative filtering, voting, averaging across repeated fits or different denominators could explain the differences. These checks are conditional. They do not prove an incorrect result or establish misconduct.

[Fold counts](public_folds.csv) · [Accuracy arithmetic](fold_accuracy.csv)

## First-volume comparison

We requested compressed prefixes from the [ADHD-200 archive](https://fcp-indi.s3.amazonaws.com/?list-type=2&prefix=data/Projects/ADHD200/RawDataBIDS/&delimiter=/). Both NYU (437 resting runs) and KKI (83) had complete coverage. A gateway outage interrupted additional sites. We excluded partially retrieved directories. No structural MRI, later time points, motion correction or classifier training are included.

1. Decode the first NIfTI volume, apply finite nonzero scaling when present, normalize signed zero and compare native shapes and SHA-256 digests of the little-endian float64 voxel arrays. All 520 were distinct. An independent NiBabel check agreed voxel for voxel on the first run in each of seven archive directories.
2. Within each directory and native shape, sample 24 evenly spaced positions per axis and compute Pearson correlations on these grids. Of 180 same-folder pairs, 59 exceeded 0.99. **None of 98,407 pairs across folders** exceeded that exploratory threshold. Differences in orientation, motion or preprocessing can defeat the check. The threshold is descriptive and cannot establish identity.

[Aggregate scan counts](voxel_screen.csv) · No participant identifiers, voxel arrays or per-person fingerprints are exported.

## Reproduction

Run in adhd/fulltext with Python, NumPy, python-docx, NiBabel and the project dependencies. Network access is required for archive checks. Run imaging_folds.py before fold_accuracy.py. Run public_folds.py to check the metadata and voxel_screen.py for the two complete sites. Run paired_volumes.py for the S3 subset and check_voxels.py for the independent parser check. Archive contents can change. See [the earlier inventory](VALIDATION.md#public-archive-check) for the distinction between file metadata and decoded volumes.
