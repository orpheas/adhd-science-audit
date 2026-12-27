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
