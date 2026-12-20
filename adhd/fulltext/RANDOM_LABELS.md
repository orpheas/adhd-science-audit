# Can repeated scans predict a coin flip?

[Follow-up using the actual study labels and size-matched controls](OBSERVED_LABELS.md)
**Yes, under one reconstruction of the published folds.** A simple nearest-neighbor method predicted random binary labels 66.5% of the time on the unbalanced split. Excluding test participants from training brought that down to 50.0%. The labels were independent fair coin flips assigned once per person in each repetition. No ADHD diagnoses were used for scoring.

This is a negative control for possible participant overlap in [Firouzi et al., Table 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11489689/#Tab8). It tests a possible shortcut in the [reconstructed split](VOXELS.md). The authors used dynamic connectivity and a neural network. We used unprocessed first-volume intensity grids. We do not know their final training lists. These scores cannot estimate the bias in their results or be subtracted from their reported accuracy.

| Supplement task | Test entries | Other run available in training | Same person closest | Random-label accuracy | After excluding test people |
|---|---:|---:|---:|---:|---:|
| S2 balanced | 131 | 42 | 37 | 64.2% | 50.0% |
| S3 unbalanced | 172 | 68 | 57 | 66.5% | 50.0% |
| S4 subtypes | 103 | 43 | 35 | 67.0% | 50.0% |
| S5 three classes | 172 | 68 | 57 | 66.5% | 50.0% |

Task names identify the source splits. All controls use **two** random labels, including S5. S3 and S5 give the same numbers and reuse subjects. Do not combine these rows as independent evidence. The unit is a retained first-scan entry. Results pool entries across folds.

## Why this works

For each test scan, we copied the label from the training scan with the highest Pearson correlation on a 24 × 24 × 24 intensity grid. Two runs of one person always share their random label. For two different people, the labels agree half the time on average. In S3 the same person was closest 57 times, giving an exact expectation of (57 + 115/2) / 172 = **66.57%**. The simulation mean over 10,000 random assignments was 66.542%. This demonstrates that two different acquisitions can carry enough stable information to create an evaluation shortcut without any exact image duplication.

## Checks and boundaries

- We used the [public scan exclusions](public_folds.csv) and treated the other four folds as training. We tested Scan 1 only. Removing every test participant from training, or retaining only first runs in training, eliminated all same-person matches. Both controls have an expected accuracy of 50%.
- Restricting the grid to the central half of each axis gave 57 same-person matches in S3, again out of 172. This sensitivity check reduces reliance on image borders. It does not isolate a particular biological or acquisition mechanism.
- The model never uses a participant identifier as a feature. Public identifiers serve only to construct folds, assign consistent random labels and check whether the closest scan is a second run. Only aggregates are exported.
- The 10,000 repetitions vary the random labels on a fixed set of scans. They are not independent cohorts. No later volumes or structural scans enter this experiment. A definitive evaluation requires the original training manifests and a rerun with participant-level splits before preprocessing and segmentation.

[All results](leakage_control.csv) · [Code](leakage_control.py) · [Tests](test_leakage_control.py)

Run `python leakage_control.py` with the imaging dependencies and network access. The reported run reused the previously decoded NYU grids and frozen supplement. Run `python -m unittest test_leakage_control` offline to check the aggregate arithmetic and synthetic repeated scans. The seed is 2026. Scores in the CSV are percentages.
