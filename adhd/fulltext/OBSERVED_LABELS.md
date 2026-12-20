# How repeat scans affect a simple classifier using the study labels

**On the unbalanced ADHD versus typical development task, separating participants reduced accuracy from 69.8% to 54.1%.** The same 172 test entries were scored both times. Always choosing the most common training class got 62.2% right. After separation, the classifier's average recall across the two classes was 50.1%.

This is a sensitivity experiment on the [published fold lists](https://pmc.ncbi.nlm.nih.gov/articles/PMC11489689/#Tab8). We used the first 3D image of each public NYU resting run and a simple nearest-neighbor method. Firouzi et al. used dynamic functional connectivity and Skip-Vote-Net. **The 15.7 percentage point drop applies only to our experiment.** It cannot be subtracted from the authors' reported 97.23%. Their final training lists and a participant-separated rerun would be needed to evaluate that model.

## Same test entries, different training data

| Task | Test entries | Other four folds | Exclude test participants | Remove unrelated runs instead, mean | Training majority |
|---|---:|---:|---:|---:|---:|
| S2 balanced split | 131 | 66.4% | 52.7% | 66.5% | 45.0% |
| S3 unbalanced split | 172 | 69.8% | 54.1% | 69.3% | 62.2% |
| S4 ADHD subtypes | 103 | 62.1% | 47.6% | 61.2% | 61.2% |
| S5 three classes | 172 | 58.7% | 39.0% | 58.5% | 37.2% |

We pooled correct decisions across the five test folds. S2 and S3 combine ADHD subtypes. S4 distinguishes the two subtypes. S5 distinguishes both subtypes and typical development. The tasks reuse participants. They are not independent replications.

## What accounts for the difference?

- In S3, 68 test entries had a second run in another fold. For 57, that run was the closest match, guaranteeing the same study label. Excluding only each query's own other scan changed 25 correct decisions to incorrect ones. Excluding all participants in the current test set changed 30 correct decisions to incorrect and three incorrect to correct, for 27 fewer correct overall.
- To check whether simply reducing the training set caused the drop, we kept the repeats and removed equally many unrelated second runs in each fold, matching the removed class counts exactly. Over 1,000 draws, S3 accuracy ranged from 67.4% to 70.9%. This range describes the draws on a fixed sample. It is not a confidence interval. Using class counts makes this a diagnostic control, not a deployable method.
- Restricting the grid to the central half of each axis gave 73.8% before versus 56.4% after separation. Using only first runs for both training and testing gave 51.2% on the full grid.
- The [random-label control](RANDOM_LABELS.md) showed that a similar shortcut can occur without any relationship between brain features and labels. These results do not establish fraud or diagnose individuals.

## Reproduction

Use the [public run exclusions](VOXELS.md) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11489689.1/41598_2024_74282_MOESM1_ESM.docx). In each listed fold, score retained Scan 1 entries. Copy the study label from the training scan with the highest Pearson correlation on the 24 × 24 × 24 grid. Participant numbers are used only for matching labels and enforcing exclusions. The majority baseline uses one first run per training participant. Balanced accuracy is mean recall across classes. Training and evaluation rules are conditional on the scan-index interpretation of the supplement.

Run observed_labels.py and matched_removal.py with the [existing dependencies](VOXELS.md) for [all comparisons](observed_labels.csv) and [size-matched controls](matched_removal.csv). The latter uses seed 2026. The reported run reused the cached grids and supplement. The repeat_nearest column always refers to the original other-folds comparison. We independently verified all eight main correct counts with SciPy correlation distance. Run python -m unittest test_observed_labels for offline checks. Only aggregate results are published.
