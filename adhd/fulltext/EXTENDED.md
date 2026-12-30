# ADHD full texts beyond the historical top 100

[31 full-text links](#article-links) · [Evidence register](extended_evidence.csv) · [Calculation script](extended_checks.py) · [Results](extended_checks.txt) · [Top 100](TOP_100.md)

**[Imaging follow-up](IMAGING_RECHECK.md)**. The medication subgroup counts at rank 246 conflict with Figure 5. At rank 160 the strongest network result is sensitive to correction across densities.

Two other findings affect how specific results should be used. **The parent inattention cutoff at rank 110 is less informative than the abstract suggests. At rank 160, none of 11 reported brain regions clears a correction for 90 regional tests.** Neither check establishes data fabrication.

## Rank 110 · What does a high parent SNAP-IV score predict?

[Bussing et al., Table 5 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC3623293/)

The abstract summarizes parent scores above 1.8 as having a likelihood ratio greater than 3 for diagnosis. The Results and Discussion give different thresholds by symptom domain. The diagnostic rows of Table 5 support the Discussion’s distinction.

| Parent score | Among cases | Among noncases | Positive likelihood ratio |
|---|---:|---:|---:|
| Inattention >1.8 | 66/137 | 29/127 | **2.11** |
| Inattention >2.4 | 43/137 | 8/127 | 4.98 |
| Hyperactivity/impulsivity >1.8 | 52/111 | 23/153 | 3.12 |

We combined the two inattention bands above 1.8 before dividing the fraction of cases above threshold by the corresponding fraction of noncases. At a hypothetical prior probability of 20%, a ratio of 2.11 gives a **34.5%** post-test probability. A ratio of 3 would give 42.9%. The higher threshold also misses more cases. These are sample estimates for the corresponding diagnostic domains. Parent concern was a separate outcome. The paper’s caution about relying on screening scores for diagnosis remains appropriate.

## Rank 160 · How well localized are the scan differences?

[Wang et al., Statistical Analysis, Figures 3–4, Table II and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6870909/)

Motion exclusions removed 10 of 29 boys with ADHD and 7 of 27 controls. The analysis retained 39 of 56 participants. The authors compared 90 regions at a network density of 15%, chosen where the groups differed most in local efficiency. They explicitly describe the results as uncorrected.

The largest absolute regional statistic was 3.41 in the right medial orbitofrontal cortex. Assuming a two-sided pooled t test with 37 degrees of freedom gives p≈0.00158. The Bonferroni threshold for 90 regions is 0.000556. Even this strongest result falls short (adjusted p≈0.143). None of the other ten reported regions can pass that threshold. The correction is conservative for correlated regions and does not account for the choice of network density.

Treat the anatomical locations as exploratory. A [separate check of the whole-network results](IMAGING_RECHECK.md) considers how the authors chose the network density. Only summary statistics were checked. We could not assess residual motion or scan integrity from those statistics.

## Four studies measure persistence differently

| Rank and source | Recalculation | Interpretation |
|---|---|---|
| [144 · Moffitt, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591104/) | 3/61 childhood cases met the adult definition at 38 (4.9%). Of 31 adult cases, 28 lacked a childhood diagnosis (90.3%). | The adult definition deliberately left childhood symptoms and informant confirmation out of the requirements. The overlap cannot establish when symptoms first appeared. |
| [155 · Kessler, Methods and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2847347/) | The childhood group’s sex weights and persistence estimates give 0.589 × 39.7% + 0.411 × 31.5% ≈ 36.3%. Using the reported SE of 4.6 percentage points gives an approximate 95% interval of 27.3–45.3%. | The study used retrospective childhood recall. A subsample of 154 received clinical reappraisal. The team used multiple imputation for other respondents. |
| [215 · Agnew-Blais, Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5475268/) | 52/247 childhood cases persisted to age 18 (21.1%). Of 162 age-18 cases, 110 lacked a full childhood diagnosis (67.9%). | The study required evidence of at least two childhood symptoms for the onset criterion. Nine age-18 cases qualified through medication use alone. Removing those nine leaves 66.0–71.9% without a childhood diagnosis under the two extreme allocations. |
| [230 · Biederman, Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2881837/) | Among 110 boys with diagnostic data, 39 met full criteria (35.5%). Adding 24 symptomatic cases raises persistence to 57.3%, then 16 with functional impairment to 71.8%, then seven medication-only cases to 78.2%. | The widely quoted broad percentage includes several distinct outcomes. Only 39 met full criteria. |

These percentages cannot be pooled directly. Follow-up ages, informants, recruitment and case definitions differ. Even within a single cohort, changing the definition can more than double the reported percentage.

## Two additional checks

**[175 · Larson, Tables 1–2 and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3065146/).** The rounded shares with one, two and at least three comorbid conditions total 67%, consistent with Table 1’s 66.9%. The lowest and highest income groups show 30% and 8%, a ratio of 3.75, consistent with the reported 3.8. The Table 2 heading says “>3” while the text refers to three or more. Verify the cutoff before reusing that specific comparison. The two-thirds estimate concerns any comorbidity.

**[212 · Sprung, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3538403/).** The hazard ratio for two or more procedures requiring anesthesia before age two fell from 2.59 to 1.95 after propensity stratification (95% CI 1.03–3.71). Reconstructing the log-scale standard error gives p≈0.041, close to the printed .042. A single exposure (1.18, 0.79–1.77) and continuous duration (1.02 per 30 minutes, 0.99–1.04) both include the null after stratification. The association with repeated procedures cannot isolate an effect of anesthesia from the reasons for surgery.

## Additional full-text checks

[Calculations](followup_checks.py) · [Output](followup_checks.txt)

The published correction for rank 198 matters for anyone extracting treatment effects. The original table dropped a minus sign, so its lower bound appeared to exceed its own point estimate. The corrected interval spans zero, consistent with the original p=.41. The correction at rank 149 concerns artwork credit. The imaging checks here use published numbers. We did not have raw scans or participant-level predictions.

**[Rank 102](https://pmc.ncbi.nlm.nih.gov/articles/PMC6379245/) · Table 1**

Childhood methylphenidate has a listed effect size of 0.72. The adult range reaches the same value (0.42–0.72). These estimates come from different syntheses. The table cannot establish that an individual’s benefit falls with age.

**[Rank 115](https://pmc.ncbi.nlm.nih.gov/articles/PMC4618695/) · Table 2**

The two rotated SNAP-IV components account for 41.52% and 36.26% of variance. Their sum matches 77.78%. A two-component description does not establish a clinical cutoff.

**[Rank 126](https://pmc.ncbi.nlm.nih.gov/articles/PMC3572580/) · Table 1**

The DAT1 intron 8 odds ratio of 1.25 matches [rank 43](PUBLISHER.md). That source gives a 95% interval of 0.98–1.58 and a directional p of .034. The review’s point estimate alone conceals that dependence on test direction.

**[Rank 135](https://pmc.ncbi.nlm.nih.gov/articles/PMC2839489/) · Twin studies**

The parent and teacher correlations of .54 and .51 describe the observed relationship between symptoms of ADHD and autism. The review discusses genetic correlations separately. Neither statistic estimates the proportion of genes shared by the disorders.

**[Rank 149](https://pmc.ncbi.nlm.nih.gov/articles/PMC2877197/) · Results and Table 1**

The [publisher correction](https://doi.org/10.1038/mp.2010.75) adds cover artwork credit. The overall mean difference is only 27.4 − 26.9 = 0.5 copy-number variants (p=.28). The enrichment analysis concerns a selected gene set. It cannot establish a higher overall count.

**[Rank 153](https://pmc.ncbi.nlm.nih.gov/articles/PMC3340031/) · Figure 4 and classification analysis**

The initial algorithm yielded four groups in typically developing children and six in ADHD. The subsequent comparison of shared profiles uses a different grouping step. The four profiles cannot be interpreted as four ADHD-specific diagnoses.

**[Rank 156](https://pmc.ncbi.nlm.nih.gov/articles/PMC3597443/) · Follow-up and Table 2**

Retention was 135/207 versus 136/178, a difference of 11.2 percentage points. Among those followed, 30/135 versus 7/136 met current ADHD criteria, a ratio of 4.32. Outcomes of those lost remain unknown.

**[Rank 157](https://pmc.ncbi.nlm.nih.gov/articles/PMC1236991/) · Spectral analysis**

A peak at .05 Hz corresponds to 20 seconds. The integrated .02–.07 Hz band spans approximately 14–50 seconds. Its total power cannot demonstrate a fixed 20-second cycle for every child.

**[Rank 159](https://pmc.ncbi.nlm.nih.gov/articles/PMC6879185/) · Table 1 and age strata**

The total surface area estimate of d=−0.21 for 1,081 children with ADHD and 1,048 controls gives a simple independent-groups SE near .043, consistent with .04. This check does not refit the multisite model. Differences between age strata do not establish within-child recovery.

**[Rank 164](https://pmc.ncbi.nlm.nih.gov/articles/PMC3664186/) · Table 2 and longer-term analysis**

Within-person hazard ratios of .68 and .59 correspond to 32% and 41% lower conviction rates during medicated periods. Medication status in early 2006 did not clearly predict 2009 outcomes after adjustment for 2009 treatment (HR .94, CI .83–1.07). Concurrent association cannot establish lasting prevention.

**[Rank 170](https://pmc.ncbi.nlm.nih.gov/articles/PMC1764142/) · Table 3**

Applying the paper’s attributable-fraction formula to the rounded inputs yields 18.4%, 21.1% and 32.2% for smoke, lead and either exposure. The first two overlap. The estimated 480,000 cases depend on causal assumptions the observational study cannot verify.

**[Rank 174](https://pmc.ncbi.nlm.nih.gov/articles/PMC2965350/) · Table 1**

The variant rate ratio is (57/366)/(78/1047) = 2.09. It remains 1.68 among 319 children with IQ ≥70. The subgroup with IQ below 70 has 14 events among 33 children. These are counts of variants, not necessarily distinct carriers. The two IQ strata account for 352 of 366 cases.

**[Rank 181](https://pmc.ncbi.nlm.nih.gov/articles/PMC3101894/) · Table 1**

The three subtype counts sum to 606 males and 252 females. Dividing the reported prevalence estimates (12.58%/5.52%) reproduces 2.28. Dividing counts gives 2.40 because the denominators differ.

**[Rank 184](https://pmc.ncbi.nlm.nih.gov/articles/PMC4869784/) · Table 1**

In the Samyn entry, 31 ASD + 30 ADHD + 148 typically developing participants equals 209. The Lawson entry contains 70 ASD and 55 ADHD participants without a third group. Those designs answer different questions about diagnostic specificity.

**[Rank 198](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382075/) · Corrected Table 2**

The [official erratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC4718926/) puts the active-control interval for the most proximal total ADHD rating at −0.23 to 0.55 and arithmetic at −0.11 to 0.13. Their midpoints match 0.16 and 0.01. Both intervals include zero. The active-control trials do not establish an overall symptom benefit.

**[Rank 201](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563110/) · Table 3 and prediction results**

Procedure 5 reports 77.0% accuracy for combined ADHD versus controls. With 52 per group, sensitivity 75% and specificity 76.9% imply 39 + 40 = 79 correct out of 104, or 76.0%. The other five rates agree within 0.1 percentage point. This small discrepancy leaves the overall interpretation unchanged.

**[Rank 203](https://pmc.ncbi.nlm.nih.gov/articles/PMC3128746/) · Table 1, Flapper entry**

Both child and parent reports show worse quality of life in 23 children with ADHD and developmental coordination disorder versus 23 healthy controls. These two ratings cover the same families. This comparison cannot separate the effects of the two diagnoses.

**[Rank 211](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989497/) · Table 2 and pooled results**

Z=3.97 gives two-sided p≈.000072 for the pooled reward-anticipation difference (d=.48). The monetary incentive delay subset gives d=.58 and Z=4.13. Both support the reported direction. The subset overlaps the main analysis.

**[Rank 213](https://pmc.ncbi.nlm.nih.gov/articles/PMC2683039/) · Table 1 and covariates**

With 18 children in each of three groups, baseline IQ F(2,51)=6.38 gives p≈.0034, consistent with .003. Mean IQ differed by about 18 points between the typically developing and ASD groups. The authors included IQ as a covariate.

**[Rank 214](https://pmc.ncbi.nlm.nih.gov/articles/PMC2928252/) · Tables 1–2**

423 + 909 + 732 gives 2,064 trios. The leading Z=4.874 gives two-sided p≈1.09×10⁻⁶, consistent with the paper. It misses the stated 5×10⁻⁸ threshold.

**[Rank 232](https://pmc.ncbi.nlm.nih.gov/articles/PMC6324288/) · Tables 1–2**

Diagnosed prevalence increased from 6.1% to 10.2%, a rise of 4.1 percentage points or 67% relative to baseline. The endpoint is survey weighted. This study cannot distinguish changes in recognition from changes in underlying symptoms.

**[Rank 245](https://pmc.ncbi.nlm.nih.gov/articles/PMC3774416/) · Table 1 and GAIN discussion**

The listed rs2295426 p of 10⁻⁵ is 200 times the 5×10⁻⁸ threshold. The 909 GAIN/IMAGE trios also appear at rank 214. Treat overlapping cohorts as dependent evidence.

**[Rank 246](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/) · Table 1, exclusions and Figure 5**

Four sites contributed 255 ADHD and 316 control scans. Eight motion exclusions and 12 control exclusions related to medication records reconcile the final 247 and 304. Matching average displacement alone cannot rule out residual motion effects. [Figure 5](IMAGING_RECHECK.md) lists at least five more children with known medication status than expected.

## Retrieval and limits

We checked the [historical citation list](impact.csv) against NCBI’s PMID-to-PMC conversion service through rank 250. Of 33 linked records at ranks 101–250, we verified 24 XML bodies and seven HTML articles. Ranks 120 and 239 supplied landing pages with PDF links but no retrievable full body in this pass. The register identifies one or more sections checked in each of the 31 papers. The two indexed corrections were read alongside the original articles. These checks do not constitute full replications.

A separate Europe PMC title and publication-year search for all 53 outstanding top-100 papers yielded no verified new match. A later [publisher search](PUBLISHER.md) raised coverage to 51/100. This extension uses published summaries and tables. It does not reproduce participant-level analyses. Run `python extended_checks.py` with SciPy to regenerate the numerical checks.

## Article links

Citation counts come from the historical snapshot. A section name indicates what we checked in this pass.

| Rank | Citations | Original article | Review status |
|---:|---:|---|---|
| 102 | 460 | [Live fast, die young? A review on the developmental trajectories of ADHD across the lifespan.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6379245/) | Table 1 |
| 110 | 446 | [Parent and teacher SNAP-IV ratings of attention deficit hyperactivity disorder symptoms: psychometric properties and normative ratings from a school district sample.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3623293/) | Table 5 and Discussion |
| 115 | 439 | [Categorical and Dimensional Definitions and Evaluations of Symptoms of ADHD: History of the SNAP and the SWAN Rating Scales.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4618695/) | Table 2 |
| 126 | 429 | [What have we learnt about the causes of ADHD?](https://pmc.ncbi.nlm.nih.gov/articles/PMC3572580/) | Table 1 |
| 135 | 411 | [Shared heritability of attention-deficit/hyperactivity disorder and autism spectrum disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2839489/) | Twin studies |
| 144 | 399 | [Is Adult ADHD a Childhood-Onset Neurodevelopmental Disorder? Evidence From a Four-Decade Longitudinal Cohort Study.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591104/) | Methods and Figure 1 |
| 149 | 394 | [Rare structural variants found in attention-deficit hyperactivity disorder are preferentially associated with neurodevelopmental genes.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2877197/) | Results and Table 1 |
| 153 | 390 | [Distinct neuropsychological subgroups in typically developing youth inform heterogeneity in children with ADHD.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3340031/) | Figure 4 and classification analysis |
| 155 | 387 | [Patterns and predictors of attention-deficit/hyperactivity disorder persistence into adulthood: results from the national comorbidity survey replication.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2847347/) | Sample and Table 1 |
| 156 | 387 | [Clinical and functional outcome of childhood attention-deficit/hyperactivity disorder 33 years later.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3597443/) | Follow-up and Table 2 |
| 157 | 385 | [Varieties of attention-deficit/hyperactivity disorder-related intra-individual variability.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1236991/) | Spectral analysis |
| 159 | 383 | [Brain Imaging of the Cortex in ADHD: A Coordinated Analysis of Large-Scale Clinical and Population-Based Samples.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6879185/) | Table 1 and age strata |
| 160 | 382 | [Altered small-world brain functional networks in children with attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6870909/) | Preprocessing, Figures 1, 3–4 and Table II |
| 164 | 374 | [Medication for attention deficit-hyperactivity disorder and criminality.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3664186/) | Table 2 and longer-term analysis |
| 170 | 368 | [Exposures to environmental toxicants and attention deficit hyperactivity disorder in U.S. children.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1764142/) | Table 3 |
| 174 | 365 | [Rare chromosomal deletions and duplications in attention-deficit hyperactivity disorder: a genome-wide analysis.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2965350/) | Table 1 |
| 175 | 365 | [Patterns of comorbidity, functioning, and service use for US children with ADHD, 2007.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3065146/) | Tables 1–2 and Figure 1 |
| 181 | 359 | [Sex and age differences in attention-deficit/hyperactivity disorder symptoms and diagnoses: implications for DSM-V and ICD-11.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3101894/) | Table 1 |
| 184 | 358 | [A review of executive function deficits in autism spectrum disorder and attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4869784/) | Table 1 |
| 198 | 344 | [Cognitive training for attention-deficit/hyperactivity disorder: meta-analysis of clinical and neuropsychological outcomes from randomized controlled trials.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382075/) | Corrected Table 2 |
| 201 | 341 | [Distinct neural signatures detected for ADHD subtypes after controlling for micro-movements in resting state functional connectivity MRI data.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563110/) | Table 3 and prediction results |
| 203 | 338 | [The quality of life of children with attention deficit/hyperactivity disorder: a systematic review.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3128746/) | Table 1, Flapper entry |
| 211 | 331 | [Ventral-striatal responsiveness during reward anticipation in ADHD and its relation to trait impulsivity in the healthy population: a meta-analytic review of the fMRI literature.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989497/) | Table 2 and pooled results |
| 212 | 329 | [Attention-deficit/hyperactivity disorder after early exposure to procedures requiring general anesthesia.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3538403/) | Table 3 |
| 213 | 327 | [Examining executive functioning in children with autism spectrum disorder, attention deficit hyperactivity disorder and typical development.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2683039/) | Table 1 and covariates |
| 214 | 327 | [Meta-analysis of genome-wide association studies of attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2928252/) | Tables 1–2 |
| 215 | 326 | [Evaluation of the Persistence, Remission, and Emergence of Attention-Deficit/Hyperactivity Disorder in Young Adulthood.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5475268/) | Methods and Results |
| 230 | 318 | [How persistent is ADHD? A controlled 10-year follow-up study of boys with ADHD.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2881837/) | Results and Table 1 |
| 232 | 318 | [Twenty-Year Trends in Diagnosed Attention-Deficit/Hyperactivity Disorder Among US Children and Adolescents, 1997-2016.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6324288/) | Tables 1–2 |
| 245 | 308 | [Genome-wide association studies in ADHD.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3774416/) | Table 1 and GAIN discussion |
| 246 | 308 | [Abnormal functional connectivity in children with attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/) | Table 1, exclusions and Figure 5 |
