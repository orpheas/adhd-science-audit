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

### Does the reported 42% rise hold up?

**Yes, for parent reports that a clinician had ever diagnosed ADHD.** The 2003, 2007 and 2011 surveys cover separate samples of children aged 4–17. The change from 7.749% to 10.976% is 3.23 percentage points, or 41.65% relative to 2003. These surveys cannot isolate changes in underlying symptoms from changes in recognition, access to care and reporting.

[Original Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4473855/#T2) · [Published ratios](nsch_table2.csv) · [Recalculated ratios](nsch_ratios.csv) · [Rates](nsch_rates.csv) · [Trend tests](nsch_age.csv) · [Python](nsch_trend.py)

| Outcome | 2003 | 2007 | 2011 | 2011 landline sample only |
|---|---:|---:|---:|---:|
| Ever diagnosed | 7.749% | 9.480% | 10.976% | 10.482% |
| Current ADHD | — | 7.208% | 8.840% | 8.374% |
| Current ADHD and medication | — | 4.757% | 6.083% | 5.790% |

The lifetime analyses include 79,264, 73,123 and 76,015 respondents. All 24 selected prevalence ratios and their 48 confidence limits agree at printed precision across the overall, sex and age rows. A small rounding difference remains for the 2003 rate. The public file gives 7.7487%, which rounds directly to 7.7%, while Table 2 gives 7.8%. Rounding first to 7.75% could explain this.

**Phone sampling matters.** The first two surveys used landlines. With 2011 restricted to the landline sample, the increase in lifetime diagnosis since 2007 falls from 15.8% to 10.6% (ratio 1.106, 95% CI 1.024–1.194). Standardizing both years to the 2007 distribution across 51 jurisdictions, two sex categories and three age groups gives 9.48% in 2007 versus 10.32% for 2011 landline respondents. The increase persists. These checks retain the released weights. The phone number sampled does not identify all phone services a household used. The exercise cannot recover households missed in 2007 or determine how much of the rise sampling caused.

### A qualification for ages 15–17

The Results describe similar increases in the two intervals for all but two subgroups. The same paragraph separately reports that growth leveled off among older teens. The data support that latter observation. Among ages 15–17 the rates were 9.57%, 13.60% and 14.02%. The first increase was 4.03 points and the second was 0.42 points.

We compared successive four-year changes with the contrast [1, −2, 1]. On the log-odds scale this reproduces both named exceptions, with F = 4.05 for a high school education and F = 7.30 for the combined “other” race category. It also reproduces the joint age-by-year test (F = 2.57, p = .0359). On this scale the older teen contrast gives F = 7.02, p = .00805. On the percentage-point scale it gives p = .0218. This is a further nominal exception to the general wording. It does not overturn the national trend. These tests are exploratory, with many possible subgroup comparisons. A nonsignificant contrast alone cannot establish equal slopes.

We treated waves as independent, linearized weighted proportions within state and sampling frame, and used log-scale intervals for prevalence ratios. The joint test uses the full covariance across age groups. We infer the log-odds model from the reported statistics. Our subgroup denominator degrees of freedom use valid subgroup records minus 204 strata. They are 50 lower than printed for each named exception, with no change to the nominal decisions. We used the highest valid parent or respondent education, and combined the separate multiracial and other categories in the earlier surveys. These broad categories may differ in composition across years.

To reproduce, place the [2003](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/slaits/nsch/data/nschpuf3.zip), [2007](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/slaits/nsch07/3_Dataset/nsch_2007_puf.zip) and [2011–12](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/slaits/nsch_2011_2012/03_Dataset/nsch_2011_2012_puf.zip) CDC ZIPs in a single directory. Run `python nsch_trend.py /path/to/data` from this folder with pandas, NumPy and SciPy, then `python -m unittest test_nsch`. The script checks file hashes and regenerates the three aggregate output files.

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
