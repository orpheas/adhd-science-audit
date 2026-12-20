# ADHD beyond medication | Six areas of evidence

**A scale, scan or genetic score can distinguish groups without reliably diagnosing an individual.** Intervention results depend on who rates improvement and what the control group receives. Longitudinal studies show important differences in education and health, but do not by themselves identify the causes or the effects of treatment.

[1,141 search records](papers.csv) · [588 extracted estimates](intervals.csv) · [Verification output](output.txt)

## What the reviews found

These 12 reviews were selected for breadth, complementary methods and interpretable outcomes. The findings below come from indexed abstracts. Review samples can overlap. Counts are specific to each review and should not be summed.

### Diagnosis

[Chang et al.](https://pubmed.ncbi.nlm.nih.gov/26928969/) found moderate accuracy for several pediatric rating scales. One brief questionnaire reached pooled sensitivity of 0.83 and specificity of 0.84. [Mulraney et al.](https://pubmed.ncbi.nlm.nih.gov/34958872/) examined 75 studies and 41 tools. Across studies using combined symptom scores, the area under the curve was 0.82 (95% CI 0.78–0.86). No measure in that analysis met both 0.80 thresholds. Different study sets, informants and cutoffs limit direct comparison. An AUC of 0.82 does not mean that 82% of children who screen positive have ADHD.

### Neuroscience

[Samea et al.](https://pubmed.ncbi.nlm.nih.gov/30790635/) combined 96 pediatric imaging studies and found no consistent regional pattern in the main pooled analysis. Some narrower task analyses showed differences. [Parlatini et al.](https://pubmed.ncbi.nlm.nih.gov/37479785/) reviewed 129 white-matter studies. The reported differences did not remain significant in a sensitivity analysis restricted to higher-quality datasets. These reviews do not validate a stand-alone diagnostic scan. They leave open how brain networks differ across populations.

### Genetics

[Li et al.](https://pubmed.ncbi.nlm.nih.gov/33492530/) analyzed 12 effect sizes covering 40,088 people, predominantly of European ancestry. Squaring the pooled correlations of 0.190 and 0.201 reproduces **3.6% and 4.0%** of variation explained in those samples. This is the predictive performance of the scores studied, not total heritability or an individual's probability of ADHD. [Green et al.](https://pubmed.ncbi.nlm.nih.gov/35988304/) reviewed 33 pediatric studies and pooled 16. Higher scores were associated with ADHD diagnosis, while the pooled association with persistence over time was inconclusive (OR 1.09, p = .62).

### Environmental factors

[Huang et al.](https://pubmed.ncbi.nlm.nih.gov/29288161/) pooled 15 cohort and five case-control studies of maternal smoking in pregnancy. The odds ratio for ADHD in offspring was 1.60 (95% CI 1.45–1.76). [Kim et al.](https://pubmed.ncbi.nlm.nih.gov/33069318/) examined 63 meta-analyses and reported the same estimate, while highlighting familial and genetic confounding. The repeated estimate should not be counted as independent replication. These data cannot tell us how much of the association is causal.

### Behavioral interventions

[Rimestad et al.](https://pubmed.ncbi.nlm.nih.gov/27179355/) analyzed 16 studies involving 1,003 preschool children with ADHD or symptoms. Parents reported improvement in symptoms (Hedges' g = 0.51). Independent assessment detected improvement in negative parenting, with no statistically significant change in ADHD symptoms. The choice of reporter changes the conclusion.

[Young et al.](https://pubmed.ncbi.nlm.nih.gov/27554190/) identified nine studies of cognitive behavioral therapy in adults. Four trials against waiting lists yielded a standardized mean difference of 0.76 (0.21–1.31). Three against active controls yielded 0.43 (0.14–0.71). Both favor CBT. These separate sets of trials do not establish that the estimates differ significantly from each other. A normal approximation from the rounded intervals gives two-sided p values of .0068 and .0031, close to the printed .006 and .004.

### Long-term outcomes

[Erskine et al.](https://pubmed.ncbi.nlm.nih.gov/27663939/) included 114 studies of ADHD or conduct disorder, with 98 contributing to meta-analyses. In the ADHD comparisons, the odds of failing to complete high school were higher (OR 3.7, 95% CI 2.0–7.0). [Catalá-López et al.](https://pubmed.ncbi.nlm.nih.gov/35157020/) pooled eight ADHD mortality studies and reported a relative risk of 2.13 (1.13–4.02). The authors rated confidence low and found very high heterogeneity (I² = 98%). Absolute risk depends on baseline risk and follow-up. Neither comparison estimates the effect of taking medication.

## What the numerical audit found

Of 1,141 search records, 1,124 had abstract text. The parser recognized 588 labelled estimates with 95% confidence intervals in 201 abstracts. **579 fell inside the printed bounds in the stated order. Nine needed review.** We checked all nine against the indexed abstract and examined four available PMC full texts. A flagged string may reflect transcription, indexing, a reversed interval or a different outcome in a paper about multiple conditions. No linked correction, retraction or expression of concern appeared for these nine in the retrieved Europe PMC metadata.

| Article | Printed estimate and interval | Review of the discrepancy |
|---|---|---|
| [Resting vagal tone](https://pubmed.ncbi.nlm.nih.gov/27073011/) | g 0.06 [0.18, 0.29] | The estimate is below both limits. Printed p = .63 also conflicts with an interval entirely above zero under the usual test. Verify the lower sign. |
| [Dietary patterns](https://pubmed.ncbi.nlm.nih.gov/30986731/) | OR 0.65 [044, 0.97] | The first limit literally reads 044. A missing decimal is plausible. The parser's 44 is not a verified value. |
| [Maternal PCOS](https://pubmed.ncbi.nlm.nih.gov/35191798/) | RR 1.43 [1.35, 1.41] | The point exceeds the upper bound. Source model needed. |
| [Computerized training](https://pmc.ncbi.nlm.nih.gov/articles/PMC10208955/) | SMD 0.12 [−0.01, −0.25] | The full-text ADHD total row for 14 trials gives **−0.01 to +0.25**, p = .06. The interval crosses zero, consistent with the authors' conclusion. |
| [Physical activity in children](https://pmc.ncbi.nlm.nih.gov/articles/PMC10415683/#F3) | SMD −0.48 [+0.85, −0.07] | Figure 3 shows **−0.46 [−0.85, −0.07]**. Weighting ten printed study effects gives −0.458. The plot supports a negative effect and differs from the prose in both the estimate and lower sign. |
| [Allergic rhinitis](https://pubmed.ncbi.nlm.nih.gov/39389122/) | OR 1.34 [0.86, 1.0] | This is an autism comparison in a multi-outcome review. Exclude from ADHD-specific interpretation. |
| [Adult exercise](https://pmc.ncbi.nlm.nih.gov/articles/PMC11907377/) | Yoga SMD 0.01 [−0.50, −0.48] | The body repeats the mismatch with p = .97. Figure 3 pools exercise types and cannot settle this subgroup value. |
| [Exercise intensity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12256947/) | SMD −0.14 [−0.68, −0.40] | Figure 9 repeats the discrepancy. Source output needed before relying on the claimed intensity difference. |
| [Brain stimulation](https://pubmed.ncbi.nlm.nih.gov/41283992/) | SMD −1.24 [−0.84, −1.63] | Reordering the bounds contains the estimate without changing the direction. |

## Scope and reproducibility

Europe PMC search on 2026-12-20, source MED, first publication 2015–2025. The [exact query](fetch.py) requires ADHD or specified diagnostic phrases in the title and either meta-analysis indexing or selected review wording. It can miss relevant work and include protocols, primary analyses and reviews with multiple diagnoses. Topic tags are overlapping title keywords for navigation. The arithmetic screen covers the entire search, including untagged records. The 12 narrative selections are purposive and independent of parser coverage.

The [parser](screen_reviews.py) checks lower ≤ estimate ≤ upper after normalizing punctuation. It misses unlabelled, differently formatted and full-text-only numbers. Passing does not establish correct pooling, study eligibility or low risk of bias. The nine flags are not an error rate for ADHD research. The [verification script](verify.py) uses printed exercise weights normalized by their sum, squared correlations, and an approximate standard error of interval width divided by 3.92 for CBT. No participant-level models were refit.

Run offline in this directory with Python 3.12. To refresh online in a separate copy, run `python fetch.py` followed by `python screen_reviews.py`. Index updates may change the snapshot.

```sh
python verify.py | diff -u output.txt -
python -m unittest discover
```
