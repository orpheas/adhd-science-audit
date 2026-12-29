# ADHD full texts beyond the historical top 100

[31 full-text links](#article-links) · [Evidence register](extended_evidence.csv) · [Calculation script](extended_checks.py) · [Results](extended_checks.txt) · [Top 100](TOP_100.md)

Two findings affect how specific results should be used. **The parent inattention cutoff at rank 110 is less informative than the abstract suggests. At rank 160, none of 11 reported brain regions clears a correction for 90 regional tests.** Neither check establishes data fabrication.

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

Treat the anatomical locations as exploratory. This calculation does not test the separate whole-network results. Only summary statistics were checked. We could not assess residual motion or scan integrity from those statistics.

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

## Retrieval and limits

We checked the [historical citation list](impact.csv) against NCBI’s PMID-to-PMC conversion service through rank 250. Of 33 linked records at ranks 101–250, we verified 24 XML bodies and seven HTML articles. Ranks 120 and 239 supplied landing pages with PDF links but no retrievable full body in this pass. The register identifies the eight selected checks above. The other 23 are available for review. Ranks 149 and 198 have indexed errata to resolve first.

A separate Europe PMC title and publication-year search for all 53 outstanding top-100 papers yielded no verified new match. A later [publisher search](PUBLISHER.md) raised coverage to 51/100. This extension uses published summaries and tables. It does not reproduce participant-level analyses. Run `python extended_checks.py` with SciPy to regenerate the numerical checks.

## Article links

Citation counts come from the historical snapshot. A section name indicates what we checked in this pass.

| Rank | Citations | Original article | Review status |
|---:|---:|---|---|
| 102 | 460 | [Live fast, die young? A review on the developmental trajectories of ADHD across the lifespan.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6379245/) | Available |
| 110 | 446 | [Parent and teacher SNAP-IV ratings of attention deficit hyperactivity disorder symptoms: psychometric properties and normative ratings from a school district sample.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3623293/) | Table 5 and Discussion |
| 115 | 439 | [Categorical and Dimensional Definitions and Evaluations of Symptoms of ADHD: History of the SNAP and the SWAN Rating Scales.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4618695/) | Available |
| 126 | 429 | [What have we learnt about the causes of ADHD?](https://pmc.ncbi.nlm.nih.gov/articles/PMC3572580/) | Available |
| 135 | 411 | [Shared heritability of attention-deficit/hyperactivity disorder and autism spectrum disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2839489/) | Available |
| 144 | 399 | [Is Adult ADHD a Childhood-Onset Neurodevelopmental Disorder? Evidence From a Four-Decade Longitudinal Cohort Study.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591104/) | Methods and Figure 1 |
| 149 | 394 | [Rare structural variants found in attention-deficit hyperactivity disorder are preferentially associated with neurodevelopmental genes.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2877197/) | Check erratum first |
| 153 | 390 | [Distinct neuropsychological subgroups in typically developing youth inform heterogeneity in children with ADHD.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3340031/) | Available |
| 155 | 387 | [Patterns and predictors of attention-deficit/hyperactivity disorder persistence into adulthood: results from the national comorbidity survey replication.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2847347/) | Sample and Table 1 |
| 156 | 387 | [Clinical and functional outcome of childhood attention-deficit/hyperactivity disorder 33 years later.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3597443/) | Available |
| 157 | 385 | [Varieties of attention-deficit/hyperactivity disorder-related intra-individual variability.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1236991/) | Available |
| 159 | 383 | [Brain Imaging of the Cortex in ADHD: A Coordinated Analysis of Large-Scale Clinical and Population-Based Samples.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6879185/) | Available |
| 160 | 382 | [Altered small-world brain functional networks in children with attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6870909/) | Preprocessing and Table II |
| 164 | 374 | [Medication for attention deficit-hyperactivity disorder and criminality.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3664186/) | Available |
| 170 | 368 | [Exposures to environmental toxicants and attention deficit hyperactivity disorder in U.S. children.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1764142/) | Available |
| 174 | 365 | [Rare chromosomal deletions and duplications in attention-deficit hyperactivity disorder: a genome-wide analysis.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2965350/) | Available |
| 175 | 365 | [Patterns of comorbidity, functioning, and service use for US children with ADHD, 2007.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3065146/) | Tables 1–2 and Figure 1 |
| 181 | 359 | [Sex and age differences in attention-deficit/hyperactivity disorder symptoms and diagnoses: implications for DSM-V and ICD-11.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3101894/) | Available |
| 184 | 358 | [A review of executive function deficits in autism spectrum disorder and attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4869784/) | Available |
| 198 | 344 | [Cognitive training for attention-deficit/hyperactivity disorder: meta-analysis of clinical and neuropsychological outcomes from randomized controlled trials.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382075/) | Check erratum first |
| 201 | 341 | [Distinct neural signatures detected for ADHD subtypes after controlling for micro-movements in resting state functional connectivity MRI data.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563110/) | Available |
| 203 | 338 | [The quality of life of children with attention deficit/hyperactivity disorder: a systematic review.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3128746/) | Available |
| 211 | 331 | [Ventral-striatal responsiveness during reward anticipation in ADHD and its relation to trait impulsivity in the healthy population: a meta-analytic review of the fMRI literature.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989497/) | Available |
| 212 | 329 | [Attention-deficit/hyperactivity disorder after early exposure to procedures requiring general anesthesia.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3538403/) | Table 3 |
| 213 | 327 | [Examining executive functioning in children with autism spectrum disorder, attention deficit hyperactivity disorder and typical development.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2683039/) | Available |
| 214 | 327 | [Meta-analysis of genome-wide association studies of attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2928252/) | Available |
| 215 | 326 | [Evaluation of the Persistence, Remission, and Emergence of Attention-Deficit/Hyperactivity Disorder in Young Adulthood.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5475268/) | Methods and Results |
| 230 | 318 | [How persistent is ADHD? A controlled 10-year follow-up study of boys with ADHD.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2881837/) | Results and Table 1 |
| 232 | 318 | [Twenty-Year Trends in Diagnosed Attention-Deficit/Hyperactivity Disorder Among US Children and Adolescents, 1997-2016.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6324288/) | Available |
| 245 | 308 | [Genome-wide association studies in ADHD.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3774416/) | Available |
| 246 | 308 | [Abnormal functional connectivity in children with attention-deficit/hyperactivity disorder.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/) | Available |
