# What did the MTA establish about long-term ADHD treatment?

**The initial medication strategy improved core symptoms at 14 months. By three years the original groups no longer differed significantly.** Families chose subsequent care after month 14. Consequently the study can track the consequences of the initial assignment, but cannot isolate the effect of taking medication continuously for years. These papers follow the same cohort and should not be counted as independent trials.

## Why the comparison changed

The Multimodal Treatment Study of Children with ADHD (MTA) randomized 579 children aged 7–9 with combined-type ADHD. It compared structured medication management, intensive behavioral therapy, both together, and usual community care. About two-thirds of children in community care also received medication during the trial.

| Assessment | Evidence and limitations |
|---|---|
| [14 months](https://pubmed.ncbi.nlm.nih.gov/10591283/) | Both strategies using structured medication management outperformed behavior therapy alone and community care on core symptoms. Combined treatment had some additional advantages over behavior therapy or community care in areas such as reading and parent-child relations. |
| [24 months](https://pubmed.ncbi.nlm.nih.gov/15060224/) | 540 participants. A smaller symptom advantage persisted ten months after the randomized treatment period ended. |
| [36 months](https://pubmed.ncbi.nlm.nih.gov/17667478/) | 485 participants. No significant differences across original groups on the assessed outcomes. The share taking medication more than half the time fell from 91% to 71% in the two medication strategies combined and rose from 14% to 45% in the behavioral arm. The gap narrowed from 77 to 26 percentage points. |
| [8 years, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3063150/#T1) | 436 participants, about 75% of the original cohort. No significant original-group differences at that assessment across 24 outcomes. Medication use also no longer differed significantly by initial assignment. Those lost to follow-up differed in family and demographic characteristics. |

**School performance.** At eight years the reported mean GPAs were 2.70 for combined treatment, 2.79 for medication management, 2.83 for behavioral therapy and 2.71 for community care. The 0.13-point spread was not statistically significant (reported p = .3354). Table 3 compares the ADHD cohort with local peers, with respective mean GPAs of 2.75 and 3.02. This second comparison addresses the burden associated with childhood ADHD. It cannot establish how the same children would have done without treatment.

**Work and daily life.** The [adult functioning paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC5113724/) examined employment, income, education and other outcomes by childhood diagnosis and symptom persistence. It did not randomize adults to ongoing medication. Europe PMC links [a 2017 correction](https://pubmed.ncbi.nlm.nih.gov/28647017/) and [a 2018 correction](https://pubmed.ncbi.nlm.nih.gov/29496133/). The publisher denied access to the correction texts. Quantitative findings from that paper are excluded pending verification.

## Adult symptoms and growth

[Swanson et al., Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6168061/) classified 476 ADHD participants by medication history through adolescence. Only 35 met the consistent-use definition, compared with 329 inconsistent and 112 negligible users. Consistency required at least 10 mg/day methylphenidate equivalent on at least half the days in every assessed interval. The symptom comparisons did not reach significance. For adult height the adjusted difference between consistent and inconsistent users was −2.358 cm (reported p = .0378). A two-sided test from t = −2.08 with 616 degrees of freedom yields p ≈ .03794.

One separate comparison needs clarification. For ADHD versus local peers, the article reports a −1.293 cm contrast and the prose gives p < .01. Table 3 prints t = −2.47 and p < .0316. The conventional two-sided p ≈ .01378 satisfies the table bound but misses the prose threshold. The adjacent standardized-height column reports p = .0079. Both measures remain below .05. This is a diagnosis comparison.

[Greenhill et al., Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7021562/) used a different analytic sample and exposure window. The 568 ADHD participants in the trajectory analysis comprised 53 consistent, 374 inconsistent and 141 negligible users. The authors estimated a 4.06 cm shorter adult height for consistent versus negligible users. Their groups also differed in household advantage, income and IQ. This association cannot establish how many centimeters any individual would gain or lose under a different regimen.

### Recalculation of all 30 F tests in Greenhill Table 2

We extracted the [PMC author manuscript XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7021562.1/PMC7021562.1.xml) and recomputed upper-tail F probabilities. For each F rounded to two decimals, we checked the range from F − .005 to F + .005 against the printed p-value's rounding interval or strict upper bound. **28 entries were compatible.** Two require checking against the original statistical output.

| Standardized height term | Printed F and degrees of freedom | Printed p | Recalculated p |
|---|---|---|---|
| Assessment time across ADHD and local peers | F(7, 4057) = 8.88 | .0519 | 6.82 × 10⁻¹¹ |
| Medication subgroup × assessment within ADHD | F(18, 405) = 2.81 | < .0001 | .000123 |

Only the first crosses .05. That row tests time across groups. The second still supports differing trajectories at .05. The printed figures alone cannot identify which field needs correction. The calculations check the deposited manuscript, without refitting models or verifying the publisher's final typesetting.

## Funding, registration and scope

The eight-year paper acknowledges NIMH funding. Adult follow-ups acknowledge NIMH and NIDA support. The adult functioning paper also discloses individual industry relationships, including a research and advisory relationship with Eli Lilly. These disclosures do not establish bias. [NCT00000388](https://clinicaltrials.gov/study/NCT00000388) lists a September 1998 start and a November 1999 first posting. That record alone cannot verify prospective outcome selection. No conclusion about publication bias follows from this single cohort.

Sources checked on 2026-12-20 include Europe PMC abstracts for the first three reports, PMC manuscripts for later reports, the registry and Europe PMC linked notices for all seven publications. No other linked correction or retraction appeared in those records. This is a targeted audit. Participant-level data, equivalence tests and long-term randomized continuation comparisons were unavailable here.

## Reproduce

Run from this directory using Python 3.12 and SciPy 1.17.0. The first two commands use the saved [inputs](table.json) and [results](checks.json). The third checks the upstream extraction online. The height t tests use the printed statistics and error degrees of freedom in Swanson Table 3a. The GPA spread and medication gaps use the published descriptive values above.

```sh
python audit.py | diff -u checks.json -
python -m unittest discover
python audit.py --refresh | diff -u table.json -
```
