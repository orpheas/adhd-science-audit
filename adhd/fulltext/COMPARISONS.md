# How the choice of comparison changes the finding

[Ranked reviews](TOP_100.md) · [Calculations](adult_checks.py) · [Survey data](wmh_overlap.csv)

## Rank 20 · The age pattern depends on unresolved inputs

[Simon et al.](https://doi.org/10.1192/bjp.bp.107.048827) report a 2.5% pooled adult prevalence and an interaction between mean age and percentage male (t = −3.42, p = .027). Their Figure 2 implies that prevalence declines with age in samples with equal proportions of men and women and increases with age when only a third are men. **I would withhold that crossover claim.** The printed t and p agree with four residual degrees of freedom, but the direction did not reproduce from the published summaries.

* Tables 1 and 3 give eight samples from six studies. Figure 1 shows seven individual estimates. Almeida Montes (149 participants, 5.37%) is absent from the plot. This does not tell us whether the regression included it.
* The Italy and New Zealand diamonds fall near 0.51% and 2.33% rather than the DSM-IV totals of 1.01% and 2.81%. They are close to the printed hyperactive–impulsive subtype rates of 0.51% and 2.34%. That similarity is a clue, not proof of a column error. The pooled diamond sits around 2.56%.
* In the separate alternative-definition columns for Italy, the combined subtype alone is printed as 98.68% against a total of 42.31%. The subtype sum is 130.92%. Both publisher HTML and PDF show this. The authors explicitly excluded alternative definitions from pooling.

| Inputs | Samples | Interaction coefficient | t | Approximate two-sided p |
|---|---:|---:|---:|---:|
| Table 3 DSM-IV totals | 8 | +.00203 | 1.29 | .266 |
| Same totals without Almeida Montes | 7 | +.00358 | 2.94 | .060 |
| Figure 1 estimates | 7 | +.00327 | 2.60 | .080 |

The coefficients use log odds per year × percentage point male. I used study-level mean age and sex composition from Table 1, an intercept, both main effects and their product. Within-sample variance was approximated by 1/[np(1−p)]. I fitted a common between-sample variance by maximum likelihood and used model-based standard errors and k−4 degrees of freedom. A separate joint optimization confirmed the coefficients. Figure estimates use diamond centers on the linear 0–8% axis of PDF page 4, rounded to hundredths for sensitivity only.

The authors' exact outcome counts, weights, coding, sample membership and software settings are needed for replication. With so few samples, uncertainty about model specification matters. These calculations cannot invalidate the pooled prevalence or infer individual trajectories from sample averages.

## Rank 22 · What was actually compared?

[Cortese et al., Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109107/#tbl1) and the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC6109107.1/mmc1.pdf) compare amphetamines with methylphenidate near 12 weeks. Our earlier review subtracted placebo contrasts. The authors provide the comparison itself, including its uncertainty.

| Outcome | Direct trial estimate (95% CI) | Network estimate (95% CI) |
|---|---|---|
| Clinician-rated symptoms, children and adolescents | 3 trials, SMD −0.32 (−0.47 to −0.16) | −0.24 (−0.44 to −0.05) |
| Withdrawal due to adverse events, children and adolescents | 6 trials, OR 1.78 (1.01 to 3.12) | 1.60 (0.94 to 2.73) |
| Clinician-rated symptoms, adults | No direct comparison in this analysis | −0.29 (−0.54 to −0.05) |

Negative standardized mean differences favor amphetamines. Odds ratios above one mean more adverse-event withdrawals on amphetamines. See Table S12, printed pp. 459–462 and 466–468. The lower triangle covers children and adolescents. The upper triangle covers adults. The two estimates share evidence and their intervals overlap. The direct withdrawal interval barely excludes one. The article's statement that active drugs did not differ in tolerability describes the network results.

The authors rate both clinician comparisons as low quality. Figure S4 (pp. 637–638) gives prediction intervals of −0.67 to +0.19 in youths and −0.74 to +0.16 in adults. Both allow a future trial to favor either medication. By contrast, the clinician-rated prediction intervals for both drugs against placebo exclude zero in both age groups. Teacher ratings for amphetamines were unavailable. The pediatric efficacy result is compatible with the authors recommending methylphenidate first after considering other outcomes. This check compares published syntheses and does not re-pool individual trials.

## Ranks 3, 32 and 76 · One US survey, two estimates

[Kessler et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2859678/) estimated 4.4% in US adults aged 18–44. [Fayyad et al., Table 2, note 3](https://doi.org/10.1192/bjp.bp.106.034389) explicitly attribute the 5.2% US estimate to using a simpler prediction equation restricted to common variables. The papers report 3,199 and 3,197 US respondents respectively. The 0.8 percentage point gap is not a time trend.

[The expanded study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5325787/) includes the earlier ten surveys, accounting for 11,422 of 26,744 respondents (42.7%). Nine of ten adult rates match to one decimal place. The Colombian national urban survey changes from 1.9% to 2.5% with n = 1,731 in both papers. The later Medellín sample is separate. The reason for the revised Colombian estimate is unresolved. The 3.4% and 2.8% overall estimates should not be counted as independent replications.

The expanded paper's prevalence paragraph ends by assigning 2.8% adult and 2.2% childhood to the lowest income group. Those are overall values. The table and preceding text give 1.4% and 0.6% in that group. The ordering remains the same.

For each of 20 surveys and the overall row, multiplying the childhood threshold and subthreshold rates by their respective conditional adult rates and adding the products can reproduce adult prevalence within rounding. Overall, 2.2% × 57.0% contributes 1.254 points and 3.7% × 41.1% contributes 1.521 points. About 55% of estimated adult cases thus come from the group recalling subthreshold childhood ADHD. This is a retrospective, imputed distribution. It cannot establish adult onset or a prospective persistence rate among children with a confirmed diagnosis.

## Ranks 8 and 46 · Did medication use fall by 62%?

[Molina et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3063150/) report a 62% decrease in their abstract. The Results and Discussion clarify the denominator. Among 406 children with complete medication data, 257 met the threshold of medication on more than half of days in the prior year at 14 months, 132 at eight years, and 99 at both assessments.

| At 14 months | Above threshold at eight years | At or below threshold at eight years |
|---|---:|---:|
| Above threshold | 99 | 158 |
| At or below threshold | 33 | 116 |

* **61.5%** of those initially above threshold fell below it or reached the cutoff (158/257). This is the closest match to the abstract.
* The number above threshold fell by **48.6%** relative to the starting count (125/257). The difference arises because 33 children crossed in the other direction.
* Among all 406, prevalence fell from 63.3% to 32.5%, a **30.8 percentage point** drop. This threshold cannot establish complete cessation or uninterrupted treatment.

The difference matters in later reviews. [Reference 72 in this paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9966311/#B72-medicina-59-00338) cites the MTA for a 62% reduction among ages 17–21. The MTA enrolled children aged 7.0–9.9 and describes ages 13–18 across its six- and eight-year visits. It cannot supply that age-specific statistic. [Another review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8093505/#B56) uses cohort-wide wording that obscures the starting denominator.

### Do the eight-year diagnosis rows agree?

[Integer reconstruction](mta_eight.py) finds one solution for each grouping if the descriptive percentages are unweighted, rounded to one decimal, use one denominator per group, and the subtype counts partition all diagnoses. We require each grouping to be compatible with Table 3 and at most 436 respondents.

| Grouping | Reconstructed ADHD diagnoses / assessed |
|---|---|
| Table 1, combined care, medication management, behavioral therapy, community care | 34/116, 33/101, 37/112, 27/105 |
| Table 2, trajectory classes 1–3 | 43/153, 58/219, 30/62 |
| Both routes to Table 3 | 131/434 (30.2%), comprising 38 combined, 11 hyperactive and 82 inattentive |

The symptom row in Table 1 lists 119, 101, 112 and 104. Those denominators cannot simply be reused for diagnoses. These inferred counts reconcile the percentages without confirming participant identities. They do not reconstruct the adjusted longitudinal models.

Of 579 randomized children, 436 participated at eight years. For the inferred 434 assessed for diagnosis, assigning all 145 remaining children either no diagnosis or a diagnosis yields extreme whole-cohort bounds of 22.6% to 47.7%. These are missing-data scenarios. The original randomized phase lasted 14 months. Similar subsequent outcomes by original assignment cannot establish the effect of continuous medication.
