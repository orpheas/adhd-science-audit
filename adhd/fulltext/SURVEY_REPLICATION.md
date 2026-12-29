# Rechecking the national ADHD surveys from the public records

## Rank 36 · The apparent discrepancy is resolved

[Visser et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4473855/#T1) · [2011 calculations](nsch2011.py) · [Weighted totals](nsch2011.csv)

**The 8.8% estimate reproduces.** Our earlier check multiplied 11.0% by 82.3%. That calculation used two different groups of respondents. Matching the denominators resolves the gap.

| Measure | Records | Weighted numerator / denominator, rounded | Recalculated | Published |
|---|---:|---:|---:|---:|
| Ever diagnosed | 76,015 | 6,351,431 / 57,867,351 | 10.976% | 11.0% |
| Ever diagnosed within the current-status sample | 75,840 | 6,200,408 / 57,716,329 | 10.743% | — |
| Current among ever diagnosed with a valid answer | 8,288 | 5,102,029 / 6,200,408 | 82.285% | 82.3% |
| Current in the current-status sample | 75,840 | 5,102,029 / 57,716,329 | 8.840% | 8.8% |
| Current diagnosis with medication | 76,003 | 3,519,725 / 57,864,324 | 6.083% | 6.1% |

Of 8,463 ever diagnosed, 175 lacked a valid current-status answer. They represent about 151,022 children after weighting. Multiplying 10.743% by 82.285% gives 8.840%. The original warning about the overall estimate is withdrawn.

We used ages 4–17, valid sex and lifetime responses, and NSCHWT. The sex restriction is inferred from Table 1. Keeping the 96 additional records with missing sex gives 8.844%, still 8.8% rounded. We excluded unanswered current status from the current denominator. The medication column matches the printed sample size when only 12 current cases with missing medication status drop out. This reconstruction does not establish the authors' exact code. One small difference remains in the sex breakdown. Boys' current diagnosis gives 12.048% versus 12.1% printed.

## Rank 41 · What changed when Census revised the weights?

[Danielson et al., Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834391/#T1) · [2016 calculations](nsch2016.py) · [Results](nsch2016.csv) · [Published ratios](nsch2016_published.csv)

**The original file reproduces the national estimates and all 32 selected prevalence ratios with both confidence limits at printed precision.** The 2024 revision shifts some subgroup comparisons. The survey measured parent reports. The sample design and ages changed between surveys.

| Measure | Original file | Revised file |
|---|---:|---:|
| Ever diagnosed, ages 2–17 | 9.37% | 9.14% |
| Current ADHD | 8.37% | 8.17% |
| Medication among current cases | 61.99% | 62.00% |
| Behavioral treatment among current cases | 46.68% | 47.55% |
| Both treatments | 31.73% | 32.64% |
| Medication alone | 30.34% | 29.48% |
| Behavioral treatment alone | 14.92% | 14.83% |
| Neither | 23.02% | 23.05% |

Both files have the same 50,212 household IDs and identical selected ADHD answers. Census [revised its weights and imputation](https://www2.census.gov/programs-surveys/nsch/technical-documentation/NSCH_Weighting_Revisions.pdf) and [updated race reporting](https://www2.census.gov/programs-surveys/nsch/technical-documentation/NSCH_Enhancements_Technical_Document.pdf). All weights changed, along with 1,340 values of SC_RACER and nine of SC_HISPANIC_R. These are two releases of one survey, not a time trend.

The lifetime question had 45,736 valid responses at ages 2–17. The study treated 94 unknown current statuses among 4,734 ever diagnosed as noncurrent. Dropping those 94 gives 8.40% instead of 8.37%. The published population medication figure of 5.1% is consistent with using all 46,100 age-eligible records (5.096%). Using the lifetime-question sample gives 5.165%. The four treatment combinations use 4,222 current cases with both answers.

### Two of 32 comparisons change sides of the 95% threshold

We checked eight contrasts across sex, age, race, ethnicity and language for four outcomes. Both changes involve the survey's heterogeneous “Other” race category compared with White children. Its composition changed. Neither effect reversed direction.

| Prevalence ratio | Original and 95% interval | Revised and 95% interval |
|---|---:|---:|
| Current ADHD | 0.782 (0.635–0.964) | 0.846 (0.701–1.022) |
| Behavioral treatment among current cases | 1.213 (0.987–1.491) | 1.207 (1.005–1.449) |

These are unadjusted, exploratory comparisons. Neither a threshold crossing nor the broad survey category identifies a cause. The estimates use the child weight FWC and Taylor linearization of log ratios by state and sampling stratum, one child per household. We retained out-of-domain records with zero influence. We did not reproduce the multiply imputed income or education analyses.

The authors also describe the most frequent treatment combination by age. We tested the gap between the top two observed categories using a signed indicator per respondent. All three original 95% intervals include zero. For ages 6–11, combined treatment led medication alone by 5.78 percentage points (−1.86 to 13.43), rising to 8.40 (0.81 to 16.00) in the revision. These exploratory contrasts do not measure clinical effectiveness.

## Reproduction

Download the [CDC 2011–12 file](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/slaits/nsch_2011_2012/03_Dataset/nsch_2011_2012_puf.zip), [original 2016 SAS file](https://www2.census.gov/programs-surveys/nsch/datasets/2016/nsch_2016_topical.zip) and [revised 2016 Stata file](https://www2.census.gov/programs-surveys/nsch/datasets/2016/nsch_2016_topical_Stata.zip) to one directory. The scripts check the archive fingerprints. Only aggregate outputs are stored here.

```sh
python nsch2011.py /path/to/data/nsch_2011_2012_puf.zip > /tmp/rep2011.csv
python nsch2016.py /path/to/data > /tmp/rep2016.csv
diff -u nsch2011.csv /tmp/rep2011.csv
diff -u nsch2016.csv /tmp/rep2016.csv
python -m unittest test_nsch
```

The scripts use pandas and NumPy. Europe PMC and Crossref did not identify linked corrections for either paper in this pass. The Census revision concerns the survey files.
