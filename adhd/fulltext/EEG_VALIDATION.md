# What can EEG classifiers tell us about a new patient?

**One claim of model superiority needs verification.** The two published test statistics exceed what an ordinary comparison of the described fold accuracies could produce. In a separate study, holding out each person increased the number of misclassified signals nearly fivefold. Neither result establishes manipulation.

These four targeted checks concern electrical recordings. They do not authenticate scans, reproduce model training or estimate clinical accuracy across studies.

## Dubreuil-Vall et al. · The accuracy ranking survives, its statistical certainty is unclear

[Methods, Results and Figure 4A](https://pmc.ncbi.nlm.nih.gov/articles/PMC7160297/#F4) report that the convolutional network outperformed two alternatives. The authors classified each adult by averaging frame scores and applying a threshold. Each fold held out one of 20 ADHD participants and one of 20 controls. All 400 pairs were tested, so each adult contributed to 20 test folds.

| Event-related EEG comparison | Accuracy | Reported absolute t | Upper bound, paired folds | Upper bound, unpaired folds |
|---|---:|---:|---:|---:|
| CNN vs recurrent network | 88% vs 86% | 34 | 5.05 | 1.96 |
| CNN vs shallow network | 88% vs 78% | 132 | 10.61 | 6.77 |

Bounds rounded upward. We allowed ±0.5 percentage points for each displayed mean. The means themselves are feasible. The article specifies a t-test but does not clearly identify the input observations for each statistic. **If the tests compared the 400 two-person fold accuracies, neither reported statistic fits.** A test on another quantity would need its own explanation. We need the paired predictions, test inputs, degrees of freedom and code to resolve this.

### How to check the limits

A fold can score only 0, 50 or 100 percent. For a paired difference D in percentage points, D² ≥ 50|D|. Averaging gives mean(D²) ≥ 50|mean(D)|. Subtracting the squared mean bounds the variance from below. With n = 400 and maximum absolute mean gap g = 3 or 11 points, the ordinary paired statistic therefore satisfies

    |t| ≤ sqrt((n − 1) g / (50 − g)).

For a single fold score X, (X − 50)(X − 100) ≥ 0. For mean m above 50 the variance with divisor n is at least (m − 50)(100 − m). Take the smaller endpoint value over each rounding interval, add the two floors and divide by n − 1 to bound the squared unpaired standard error from below. Equal sample sizes give the same denominator for Welch and pooled tests.

These are arithmetic limits, not corrected tests or estimates of the actual p-values. Repeated participants and overlapping training sets also undermine a simple independent-fold interpretation. The bounds cannot tell us whether either difference would remain significant after accounting for dependence.

## Barua et al. · Performance falls when the person is held out

[Figure 3 and Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9600696/#diagnostics-12-02544-f003) disclose both validation results. Matching the true-class row totals to the dataset gives 2,330 healthy and 1,843 ADHD signals, each four seconds long.

| Selected result | Correct signals | Errors | ADHD signals detected | Healthy signals correctly classified |
|---|---:|---:|---:|---:|
| Ten-fold | 3,988/4,173 (95.57%) | 185 | 1,701/1,843 (92.3%) | 2,287/2,330 (98.2%) |
| Leave one subject out | 3,252/4,173 (77.93%) | 921 | 1,339/1,843 (72.7%) | 1,913/2,330 (82.1%) |

The best voting row changes from 11 to 1. Comparing the same row numbers still gives 95.57% versus 75.99% for row 11 and 94.49% versus 77.93% for row 1. **All 14 individual channels and all 12 voting rows scored lower** when a person was held out. Voting rows can combine different ranked channels. These results share observations and cannot be treated as 26 independent replications.

The held-out result better addresses performance on signals from new people. A person with many signals still contributes many decisions. Neither matrix gives the number of people correctly diagnosed.

## Attallah · The 99.1% result counts segments

[Figure 5 and Table 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC10968027/#biomimetics-09-00188-f005) show five models with identical row totals of 3,597 and 4,561. The C-SVM correctly classified 8,084 of 8,158 segments from 121 children. The methods describe four-second segments and random ten-fold splitting. The authors leave subject-wise testing for future work. Child-level separation across folds is unclear. The matrix alone cannot establish leakage or the accuracy for a new child.

A smaller labeling question affects all five models. Using the paper’s TN and TP assignments, C-SVM sensitivity is 4,524/4,561 (99.19%) and specificity is 3,560/3,597 (98.97%). Table 7 gives 98.9% and 99.2%. Across the five highlighted settings the sensitivity column tracks negative-class recall and specificity tracks positive-class recall within 0.1 point. Class coding and fold averaging need clarification. Overall accuracy reconciles.

## Sanchis et al. · The choice of electrodes remains exploratory

[Tables 7, 9 and 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC10877365/#tbl0110) describe a stronger split for testing new subjects. Each test group contained six ADHD and six control participants, separate from training and validation. Ten-fold validation was repeated three times. The model used two-second windows.

| Channel set | F1 | Accuracy | Recall |
|---|---:|---:|---:|
| All | .8067 | 76.09% | 85.51% |
| Forward search, 14 channels | .8281 | 78.57% | 88.32% |
| Backward search, 11 channels | .8271 | 77.32% | 90.94% |

The highlighted 11-channel set has higher recall than the 14-channel set. The latter leads by .0010 in F1 and 1.25 points in accuracy. The authors report no significant differences among the forward subsets. Selecting a compact set can be useful, but these comparisons do not establish a uniquely optimal brain region. Different protocols preclude transferring the Barua performance drop to either child study.

## Reproduction

Run `python eeg_validation.py` from this directory with version 1 PMC XML in `cache/PMC<number>/PMC<number>.1.xml` for 9600696, 10968027 and 10877365. The script reads the tables and uses manually transcribed published matrices and Figure 4A percentages. Run `python -m unittest test_eeg_validation` offline against the committed data.

[Calculations](eeg_validation.py) · [Seven matrices](eeg_matrices.csv) · [26 matched rows](eeg_votes.csv) · [Channel comparisons](eeg_subsets.csv)
