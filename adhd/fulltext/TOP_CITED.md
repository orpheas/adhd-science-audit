# Fourteen highly cited ADHD papers, checked against their evidence

[All 100 reviews, source coverage and additional checks](TOP_100.md)

**Two later citations change what the source says.** One reverses the direction of a resting-state MRI finding ([rank 6](#rank-6)). Another describes a broad persistence estimate as continued diagnosis ([rank 10](#rank-10)). A prevalence meta-analysis has two apparent table errors ([rank 14](#rank-14)). Neither changes its adjusted time-trend result.

We used the first 14 consecutive entries in the [frozen Europe PMC ranking](impact.csv), from 3,811 to 1,199 citations. The index covers 10,555 papers from 1971–2019 identified through selected reference lists. It cannot establish the most cited ADHD papers worldwide. Citation counts determined the order only.

**Depth of review.** We inspected original full-text results and tables for ranks 3, 7, 11, 13 and 14. For the other nine originals we checked indexed abstracts, using linked papers, corrections or subsequent datasets where available. Abstracts cannot resolve unreported methods. The calculations below use published summaries. No raw participant data, scans or individual genotypes were reanalyzed.

## Rank 1

### Barkley · Does one mechanism explain ADHD?

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/9000892/) · 3,811 citations

The model predicts that inhibitory problems disrupt working memory, regulation of affect and motivation, internal speech, and the analysis and recombination of behavior. It makes a stronger causal claim than simply predicting a lower average test score. The authors of the later [83-study review](#rank-5) found average differences but also substantial variation. Those findings support part of the prediction. They cannot establish that inhibition problems precede the other difficulties or explain every case.

**What would distinguish these claims?** Repeated assessments showing whether early inhibition predicts subsequent change in each proposed function after accounting for its starting level would address temporal order. A case-control comparison alone cannot do that.

## Rank 2

### Polanczyk et al. · What does 5.29% measure?

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/17541055/) · 3,436 citations

The estimate pools 102 studies with 171,756 participants aged 18 or younger. Multiplying 5.29% by the combined sample would not recover an observed count. Meta-analysis weights and different case definitions matter. The original paper reported some geographic differences, including North America versus Africa and the Middle East. The [updated analysis](#rank-14) found no clear adjusted geographic association.

The later 7.2% estimate at [rank 12](#rank-12) is 1.91 percentage points higher. For scale, the updated analysis estimated a 2.32-point difference associated with omitting the impairment requirement. This comparison illustrates how much definitions matter. It does not identify the cause of the 1.91-point gap.

## Rank 3

### Kessler et al. · Can we reconstruct the US adult prevalence estimate?

[Full text and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2859678/#T1) · 2,395 citations

The 4.4% estimate applies to ages 18–44. The authors selected 154 of 3,199 respondents for blinded clinical interviews, oversampling people with more symptoms. The unweighted interview fraction was 4.81%. Their sampling strategy makes the raw fraction diagnosed among those interviewed unsuitable as a population estimate.

| Childhood and current symptom history | Survey share | Clinical rate in stratum | Contribution in percentage points |
|---|---:|---:|---:|
| No significant childhood problems | 85.8% | 0.0% | 0 |
| Below childhood threshold | 7.5% | 7.3% | 0.548 |
| Childhood criteria without current symptoms | 4.0% | 36.6% | 1.464 |
| Childhood criteria with current symptoms | 2.6% | 84.8% | 2.205 |

Simple weighting gives **4.2163%**. The survey shares round to 99.9%. The authors combined clinical interviews with ten imputed datasets and reported 4.4% with a standard error of 0.6 percentage points. The simple calculation does not duplicate that procedure. The 0.18-point difference is insufficient evidence of an error.

[Rank 32](COMPARISONS.md) estimates 5.2% for the same US survey using fewer predictors. Its Table 2 explicitly attributes the difference to the model. The gap cannot establish an increase over time.

The largest stratum matters most to sensitivity. A hypothetical 0.5% rate there adds 0.429 points, holding the others fixed. That is an illustration, not a revised estimate. The methods also state that the DSM-IV diagnostic hierarchy rule was not applied, limiting separation from other explanations for symptoms. The direction of overall bias is uncertain.

## Rank 4

### Kessler et al. · Why 97.9% accuracy can mislead

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/15841682/) · 2,370 citations

The investigators selected six questions from 18 to optimize agreement with clinical classifications. They report 68.7% sensitivity and 99.5% specificity. That means approximately 31 misses per 100 affected people under similar conditions. Overall accuracy includes everyone without ADHD. Ranks 3 and 4 both used the NCS-R and describe a 154-person reappraisal sample. Treating them as independent validations would overstate the evidence.

In a [separate study of 40 patients with major depression](https://pmc.ncbi.nlm.nih.gov/articles/PMC5946096/), 14 screened positive on ASRS-v1.1 Part A. Reconstructing the counts from the published results gives the following.

| Definition | True positives | False positives | Misses | True negatives | Positive predictive value |
|---|---:|---:|---:|---:|---:|
| Symptom count alone | 11 | 3 | 9 | 17 | 78.6% |
| Full DSM-IV criteria | 3 | 11 | 2 | 24 | 21.4% |

The same 14 positive screens led to very different interpretations when onset and impairment mattered. Only five people met full criteria, so the second estimate is imprecise. It cannot be generalized to all adults. A [separate health-plan study](https://pubmed.ncbi.nlm.nih.gov/17623385/) reported an area under the curve of .90, a measure of discrimination across thresholds. It does not predict the fraction of positive screens confirmed in a particular clinic.

## Rank 5

### Willcutt et al. · How much do executive test scores overlap?

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/15950006/) · 2,222 citations

The review combined 83 studies with 3,734 ADHD participants and 2,969 controls. The reported standardized differences range from .46 to .69. Under an illustrative model with two normal distributions of equal variance, their overlapping area is twice the standard normal cumulative probability at minus half the standardized difference. This gives **73.0–81.8% overlap**.

That model illustrates the gap between a mean difference and an individual diagnosis. Actual overlap requires the observed score distributions. The review itself cautions that deficits were not universal.

## Rank 6

### Zang et al. · A later MRI citation reverses a result

[Indexed abstract](https://pubmed.ncbi.nlm.nih.gov/16919409/) · [2012 erratum](https://doi.org/10.1016/j.braindev.2012.01.002) · 2,161 citations

The study compared 13 boys with ADHD with age-matched controls. We traced the paper through 15 linked body paragraphs in 11 articles in the audit sample. Two passages give a clear direction for the **left sensorimotor cortex**. ALFF measures the amplitude of low-frequency fluctuations in the resting MRI signal.

| Source | Reported direction in ADHD |
|---|---|
| Currently indexed Zang abstract | Increased |
| [2022 article, reference 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9529483/) | Increased |
| [2024 article, reference 52](https://pmc.ncbi.nlm.nih.gov/articles/PMC11074862/) | **Decreased** |

This changes the interpretation of the prior work in the 2024 paper. It does not establish an error in the paper’s own classifier. The [correction metadata](https://api.crossref.org/works/10.1016/j.braindev.2012.01.002) identifies the source paper. The current abstract carries a correction marker, but the publisher’s erratum text was unavailable. We cannot attribute the reversal to the erratum or say whether a figure changed. [Passage locations](top_cited_regions.csv) identify XML body paragraphs, counting from one. Unclassified passages were not used to estimate a citation error rate.

## Rank 7

### Demontis et al. · What happened to the first 12 genetic signals?

[Full text and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6481311/#T1) · 1,849 citations

All [12 printed p-values](top_cited_loci.csv) fall below the study’s genome-wide threshold of 5 × 10⁻⁸. Five odds ratios are below one for the listed allele. Expressing each result for the higher-odds allele by taking the reciprocal where necessary gives a range of approximately 1.078–1.198. These are relative odds per allele, not absolute probabilities of diagnosis. This checks the table against the threshold, without recalculating the associations from genotype data.

The annotation paragraph names rs112984125 for the first locus, while Table 1 names rs11420276. [Check which marker was used](HUNDRED_SENSITIVITY.md) before assigning an effect to a specific variant.

The [2023 expansion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10914347/) included 38,691 cases and 186,843 controls. Six of the original 12 loci remained genome-wide significant. The other six still had p below .0008. The analysis expanded earlier cohorts and reused published data, so 6/12 cannot be interpreted as a 50% independent replication rate. The original study also reports imperfect replication in external datasets with differing case definitions.

## Rank 8

### MTA Cooperative Group · What did random assignment establish?

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/10591283/) · [Follow-up audit](../mta/README.md) · 1,753 citations

At 14 months, structured medication management and combined treatment improved core symptoms more than behavioral therapy alone or community care. About two thirds of community-care children received medication. The design compared care strategies. It cannot isolate a medication-versus-no-medication effect.

**The direct comparison matters.** Combined treatment had significant advantages over other groups on several additional outcomes where medication management did not. The authors report no significant direct differences between combined treatment and medication management. Comparing two significance labels cannot establish superiority of one active strategy. The absence of a significant difference also leaves open smaller benefits.

Of 579 randomized children, [540](https://pubmed.ncbi.nlm.nih.gov/15060224/) were assessed at two years, [485](https://pubmed.ncbi.nlm.nih.gov/17667478/) at three and [436](https://pmc.ncbi.nlm.nih.gov/articles/PMC3063150/#T1) at eight. These are 93.3%, 83.8% and 75.3%. The [eight-year medication counts](COMPARISONS.md) show that the share using medication on most days declined by 48.6% relative to baseline at 14 months. Treatment changed after month 14. The lack of a significant long-term difference by original assignment cannot determine the effect of taking medication continuously.

## Rank 9

### Faraone et al. · Does a heritability estimate validate particular genes?

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/15950004/) · 1,467 citations

This review reported a .76 heritability estimate across 20 twin studies and significant pooled associations for seven of eight candidate genes with enough studies. Those are different claims. The [later genome-wide study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6481311/) reported little support for its panel of nine proposed genes. The panels and tests differ, so this is not a one-for-one retest of the seven associations.

The later estimate of .216 (SE .014) concerns variation in underlying susceptibility tagged by common genetic variants, assuming 5% population prevalence. The twin estimate uses similarities among relatives and different assumptions. Subtracting these estimates cannot identify an environmental contribution. Neither gives the probability that a particular person’s symptoms are genetic.

## Rank 10

### Faraone et al. · Persistent symptoms, full diagnosis and recovery

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/16420712/) · 1,461 citations

At age 25, approximately **15% met full criteria**. The **65%** estimate includes people in partial remission. [One later paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9849696/) describes 65% as continuing to meet diagnostic criteria. [Another](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612406/) preserves the distinction. The broader estimate already includes the narrower group.

A separate [MTA analysis, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8810708/#T2) illustrates why the distinction matters. At a mean age of 25.12 years, 61 of 418 participants were in full remission, 191 in partial remission and 166 had persistent ADHD. Those counts sum to 418. This cohort used different criteria and enrolled children with combined-type ADHD, so the 39.7% persistent fraction cannot directly replace the older pooled estimate.

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8810708/#T3) reports 175 participants with full remission at least once. Of those, 53 had partial recurrence and 51 full recurrence. That is 104/175 (59.4%) with observed recurrence, or 104/146 (71.2%) among those whose recurrence could be judged. Follow-up opportunity differed. Neither fraction is a lifetime risk. The MTA follow-up is part of the cohort at rank 8.

## Rank 11

### Willcutt · What changes when full criteria are required?

[Full text and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3441936/#Tab1) · 1,390 citations

| Informant | Symptoms alone | Full DSM-IV criteria | Difference |
|---|---:|---:|---:|
| Parent | 8.8% in 29 samples | 6.1% in 19 samples | 2.7 points |
| Teacher | 13.3% in 24 samples | 7.1% in 4 samples | 6.2 points |

The full-criteria teacher estimate relies on only four samples. The sets differ in size and composition. The differences cannot tell us how many individual children would lose a diagnosis under a stricter rule. The 5.9% best-estimate figure comes from another 20 samples. The separate adult summary cannot measure within-person remission.

## Rank 12

### Thomas et al. · Is 7.2% a cutoff for overdiagnosis?

[Original abstract](https://pubmed.ncbi.nlm.nih.gov/25733754/) · 1,253 citations

The authors pooled 179 estimates from 175 studies and reported 7.2% (95% CI 6.7–7.8%). Few studies used random population samples. The abstract raises possible overdiagnosis above this benchmark and underdiagnosis below it. The interval quantifies uncertainty in the pooled estimate. It is not a prediction interval for a new community.

A higher local rate could reflect differences in need, sampling, service access or diagnostic practice. To assess overdiagnosis directly, a representative local sample would need reassessment against consistent criteria, including people with and without recorded diagnoses. The abstract alone cannot establish how the authors handled dependence among the 179 estimates.

## Rank 13

### Shaw et al. · Whose development was delayed by three years?

[Full text and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2148343/#T2) · 1,230 citations

The reported 824 scans reconcile with the four waves. They contributed 446, 230, 118 and 30 scans. Only 230 children had a second scan, leaving **216/446 (48.4%) with one scan**. The study combined cross-sectional and repeated measurements to estimate age trajectories.

The medians of 10.5 and 7.5 years describe when half the modeled cortical locations reached peak thickness in each group. They are not medians of individually observed peak ages. Nearby cortical locations share anatomy and were estimated from the same children. The very small reported standard errors for the point-based curves cannot be interpreted as uncertainty about an individual child. Resampling children while retaining all scans per child and refitting the surfaces would help assess uncertainty at the participant level. We did not have those data.

## Rank 14

### Polanczyk et al. · Two table discrepancies and an uncertain time trend

[Full text and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4817588/#dyt261-T2) · 1,199 citations

**Two entries in the PMC version warrant verification.** The publisher’s typeset table was unavailable for comparison. An archive conversion error remains possible.

| Entry | PMC table | Check |
|---|---|---|
| No impairment requirement, unadjusted | Difference 3.32, SE .91, 95% CI 1.50 to 45.13 | A symmetric interval centered at 3.32 with lower limit 1.50 ends near 5.14. The printed upper limit is about 46 standard errors above the estimate. |
| Geography, unadjusted likelihood ratio test | 13.01 on 1 df, p = .0429 | One degree of freedom gives p = .00031. Six gives p = .04288, consistent with the six non-reference regions. |

The first calculation is a diagnostic check, not a proposed exact correction. Both geographic p-values fall below .05. Neither entry changes the separately reported adjusted time trend. The adjusted difference associated with dropping the impairment requirement was 2.32 percentage points (95% CI .40 to 4.22).

**How much change could the analysis detect?** The adjusted publication-year coefficient was +.02 percentage points per year (95% CI −.16 to +.20, p = .836). On a decade scale that is **+.2 points, with an interval from −1.6 to +2.0**. The model found no clear linear trend. It leaves meaningful increases and decreases possible. The authors used publication year because roughly 30% of studies lacked assessment dates. This analysis does not measure changes in recorded clinical diagnoses.

## Reproduction and limits

[34 summary calculations](top_cited_checks.csv) · [12 genetic loci](top_cited_loci.csv) · [15 citation locations](top_cited_regions.csv) · [Code](top_cited.py)

Run `python -m unittest test_top_cited` from this folder to check the frozen records and selected calculations. With the original PMC cache used for the historical index present, `python top_cited.py` also extracts the rank 7 table and locates rank 6 citations again. The remaining aggregate inputs are transcribed in the script. The direction labels reflect manual review. Counts of calculations are not counts of independent findings or papers with errors.
