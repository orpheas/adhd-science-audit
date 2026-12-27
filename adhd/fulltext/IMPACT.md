> **Historical screening archive.** This earlier file includes abstract-based leads. Use the [full-text review](TOP_100.md) for current conclusions.

# Which widely cited ADHD claims need context?

[Top 100 full-text coverage](TOP_100.md)

[In-depth reviews of ranks 1–14](TOP_CITED.md) include five original full-text checks with supporting evidence. The source counts below describe the initial screen.

The [ranking](impact.csv) orders all 10,555 historical records by Europe PMC citedByCount from the December 2026 metadata snapshot, breaking ties by PMID as a string. This is a ranking within our selective 1971–2019 index. It excludes newer papers and studies missing from the extracted reference lists. Europe PMC counts differ from Google Scholar and can change. They include citations outside our study sample. The separate sample_citers column counts citing papers among 1,926 sampled articles. Neither measure establishes validity.

## What was checked

The top 100 ranged from 463 to 3,811 citations. We screened 20 full texts and 79 abstracts, with one metadata-only record. Seven had indexed notices. Only ten yielded matching numerical statements. Of 507 checks, 409 came from [one U.S. survey](https://pubmed.ncbi.nlm.nih.gov/29363986/). Results cannot estimate an error rate for highly cited research.

All 13 automated flags came from [one brain-volume paper](https://pubmed.ncbi.nlm.nih.gov/28219628/) at rank 47. The archived tables include possible missing decimal points and reversed interval endpoints. A [published correction](https://pubmed.ncbi.nlm.nih.gov/28506628/) is linked. Whether it covers those specific entries remains unresolved. No flagged p-value in this subset met our rounding-aware threshold rule.

[Individual evidence notes](impact_notes.json) cover the top 200. The first 21 comprise one full text, 19 abstracts and one availability note. Ranks 22–50 add nine full-text screens and 20 abstract reviews. Ranks 51–75 (535–647 citations) add five full-text screens and 20 abstract reviews. Abstract reviews cannot resolve details omitted from the abstract. Indexed corrections whose contents could not be verified remain open.

Ranks 76–100 (463–525 citations) add five full-text screens and 20 abstract reviews. The following manual checks are separate from the automated flags.

## Checks for ranks 176–200

This group ranges from 342 to 364 citations. Three full-text screens and 20 abstract reviews bring the running total to 34 full texts and 163 abstracts. Ranks 189 and 200 had only metadata, bringing the number without substantive assessments to three. The automated screen matched no numerical statements in this batch. The manual checks below illustrate why that does not establish accuracy.

### Three findings that affect interpretation

* [Age and sex differences, rank 181](https://pmc.ncbi.nlm.nih.gov/articles/PMC3101894/). The 9.2% figure refers to a parent-rated symptom definition. The authors did not require onset before age seven or impairment across multiple settings. They explicitly describe the criteria as DSM-IV-like. The population was drawn from families with at least four full siblings.
* [Subtype stability, rank 185](https://pubmed.ncbi.nlm.nih.gov/16061767/). Of children initially in the combined group, 31/83 (37.3%) met criteria for another subtype at least twice in six subsequent assessments. The corresponding count for initially inattentive children was 6/12 (50%). The percentages agree with the abstract. Counting a change of subtype as remission would misclassify children who still met ADHD criteria.
* [Cognitive training, rank 198](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382075/). Overall, probably blinded ratings showed a small total symptom benefit across 11 trials (0.20, 95% CI 0.01 to 0.40). Restricting to six active-control trials gave 0.22 (−0.09 to 0.53). The point estimates are similar. The restricted estimate is less precise. Crossing zero does not establish that the effects differ. Working-memory performance and clinical symptoms are separate outcomes.

### Correction and source checks

The [published erratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC4718926/) for rank 198 changes two confidence intervals in Table 2. Both corrected intervals include zero and contain the printed estimate. The authors state that the findings are unchanged. The impact label concerns interpretation of the treatment comparisons.

| Outcome | Estimate | Archived 95% CI | Corrected 95% CI | Reported p |
|---|---:|---|---|---:|
| ADHD total, active controls, raters closest to treatment (7 trials) | 0.16 | 0.23 to 0.55 | −0.23 to 0.55 | .41 |
| Arithmetic (5 trials) | 0.01 | −0.13 to 0.11 | −0.11 to 0.13 | .84 |

For [rank 196](https://pubmed.ncbi.nlm.nih.gov/16116936/), the [publisher metadata](https://api.crossref.org/works/10.1017/S003329170500499X) resolves two ambiguous strings in the index. The publisher uses centered decimal points for 0.62 and 0.64. The scope of the correction for [rank 180](https://pubmed.ncbi.nlm.nih.gov/15642646/) remains unverified.

## Checks for ranks 151–175

These papers had 365–393 citations. Five full texts and 20 abstracts bring the total to 31 full texts, 143 abstracts and one metadata record. Five papers contributed 83 automated checks. All seven flags came from rank 169. The four potentially material findings below concern interpretation, independently of those numerical flags.

* [Inhibition imaging, rank 154](https://pubmed.ncbi.nlm.nih.gov/15930054/). Matching performance and excluding prior medication exposure address two alternative explanations. Comparing 16 adolescents with ADHD with 21 healthy volunteers leaves open whether the same pattern occurs in other clinical groups.
* [Structural MRI, rank 161](https://pubmed.ncbi.nlm.nih.gov/22118249/). Differences between treated and untreated samples cannot isolate a medication effect from differences in baseline characteristics. The abstract does not establish that treatment caused the anatomical differences.
* [Neurofeedback, rank 168](https://pubmed.ncbi.nlm.nih.gov/19715181/). The earlier synthesis included before-and-after designs. A [later randomized-trial review](https://pubmed.ncbi.nlm.nih.gov/27238063/) found a standardized difference of 0.35 (95% CI 0.11–0.59) for total symptoms on the least blinded ratings. Benefits were statistically unclear with probably blinded ratings or active or sham controls. This limits the claim of specificity. Different significance results alone do not prove a difference between analyses.
* [Environmental exposures, rank 170](https://pmc.ncbi.nlm.nih.gov/articles/PMC1764142/). Table 3 explicitly warns against adding the estimates. The sum of 270,000 and 290,000 exceeds the joint estimate of 480,000 by 80,000. That difference is not a measured count of children with both exposures. The outcome required parent-reported ADHD and stimulant use. The cross-sectional analysis cannot establish preventable case counts.

### Additional numerical checks

[Imaging, rank 169](https://pubmed.ncbi.nlm.nih.gov/27276220/). Applying a two-sided normal tail to the seven printed z statistics gives .0569, .0822, .1479, .2191, .0346, .1048 and .2191. Six exceed .05. A map-specific reference distribution could change this comparison. The scope of the [first](https://pubmed.ncbi.nlm.nih.gov/28793132/) and [second](https://pubmed.ncbi.nlm.nih.gov/29344605/) corrections remains unverified. These are seven entries within one abstract.

[Variant burden, rank 174](https://pmc.ncbi.nlm.nih.gov/articles/PMC2965350/). Table 1 gives 57/366 versus 78/1,047 variants per participant. The second rate is 0.0744986, just below the three-decimal rounding boundary. Intermediate rounding to 0.0745 could explain the printed 0.075. Using the counts directly reproduces the published ratio of 2.09. This small discrepancy leaves the comparison intact.

## Checks for ranks 126–150

These 25 papers had 393–429 citations. Four full-text screens and 21 abstract reviews bring the running total to 26 full texts, 123 abstracts and one metadata record. Three interpretation issues could materially change how a result is used. None establishes a calculation error.

* [Educational outcomes, rank 133](https://pubmed.ncbi.nlm.nih.gov/17569716/). The authors report higher academic productivity with medication and behavior management. Their review did not establish gains in standardized test scores or ultimate educational attainment. Treat these as separate endpoints when citing this historical review.
* [EEG theta/beta ratio, rank 140](https://pubmed.ncbi.nlm.nih.gov/23086616/). The authors warn against treating pooled differences as reliable diagnostic evidence. The 6–13 and 6–18 age bands overlap. Variation across studies and a post hoc trend toward smaller differences make a single diagnostic threshold difficult to justify.
* [Dunedin cohort, rank 144](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591104/). Figure 1 uses two denominators. Of 61 childhood cases, 3 met the adult study definition at age 38 (4.9%). Of 31 adult cases, the same 3 met the childhood definition (9.7%). Thus 28/31 (90.3%) did not meet the childhood definition. Childhood assessments used DSM-III. Adult selection used DSM-5 symptoms with childhood onset and corroboration evaluated separately. Subthreshold childhood symptoms are compatible with these counts. A [separate cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC5814300/) excluded roughly 95% of initial positive screens for late onset after review of impairment, timing and alternative explanations. That percentage cannot be applied to the Dunedin participants.

[Obesity, rank 134](https://pubmed.ncbi.nlm.nih.gov/26315982/). The two printed odds ratios fall inside their intervals. Using the pooled percentages, (28.2 / 16.4 − 1) × 100 = 72.0% higher adult prevalence and (10.3 / 7.4 − 1) × 100 = 39.2% higher child prevalence. The corresponding differences are 11.8 and 2.9 percentage points. Separately pooled odds ratios and prevalence ratios need not match.

The indexed errata for [rank 141](https://pubmed.ncbi.nlm.nih.gov/16894395/) and [rank 149](https://pubmed.ncbi.nlm.nih.gov/19546859/) remain unverified. These records are marked for verification separately.

## Checks for ranks 101–125

These papers had 429–462 citations. Two full-text screens and 23 abstract reviews bring coverage to 22 full texts, 102 abstracts and one metadata record. The original top-100 statistics above retain their original denominator. The next 25 add 15 automated checks across two papers. Run `python check_ranked.py` from this directory to reproduce the following calculations from summary data.

* [Sleep meta-analysis, rank 103](https://pubmed.ncbi.nlm.nih.gov/19625983/). All 12 reported z and p pairs fit two-sided normal tests after allowing for rounding. A z printed as 1.96 permits p values from about .0494 to .0506. The printed daytime sleepiness result alone cannot settle which side of .05 the unrounded value falls on. The analysis covered 24 sleep measures. The 12 reported pairs do not establish how the authors addressed multiple testing.
* [SNAP-IV and SWAN, rank 115](https://pmc.ncbi.nlm.nih.gov/articles/PMC4618695/). In Study I, 71, 78 and 64 out of 847 children exceeded the combined, inattention and hyperactivity/impulsivity cutoffs. The percentages reproduce. Assuming independent observations and a fixed 5% null rate, the one-sample score statistic `(847 × .05 − count) / sqrt(847 × .05 × .95)` gives −4.52, −5.62 and −3.41. The paper reports −4.53, −5.86 and −3.47. The largest difference is for inattention. All three still yield p < .01 under this calculation. The published test details do not resolve the discrepancy. Teachers rated entire classrooms and the cutoffs used sample means and standard deviations, so the simple independent-observations model is only a benchmark.
* [Stimulant treatment and later substance use, rank 117](https://pubmed.ncbi.nlm.nih.gov/12509574/). Six studies with 1,034 participants suggested a protective association. A [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6688478/) examined 15 studies with 2,565 participants and separated substances and outcomes. Eleven studies contributed to alcohol abuse or dependence (odds ratio 0.80, 95% CI 0.46–1.38). This interval includes both benefit and harm. The later study updates the earlier evidence and is outside the ranked batch. Its alcohol-specific estimate cannot directly replace the older pooled estimate across disorders.

## Checks for ranks 76–100

* [Cortical thickness, rank 80](https://pubmed.ncbi.nlm.nih.gov/16651511/). Repeat imaging plus clinical follow-up was available for 97/163 children with ADHD (59.5%, consistent with the reported 60%). The other 66 did not meet both requirements. This does not imply they all dropped out.
* [Long-term treatment review, rank 83](https://pmc.ncbi.nlm.nih.gov/articles/PMC3520745/). The text accompanying Figure 5 counts 55/76 outcomes as favorable (72.4%). The rounded components are 38% improved against an untreated comparison, 22% improved from baseline and 12% stable from baseline. Stability counted as a benefit on the assumption that outcomes otherwise deteriorate. The authors report no concurrent untreated arm for the stability findings. The 76 outcomes came from 48 studies, so a single study could contribute multiple times. The 38% uses all outcomes as its denominator and cannot estimate the success rate among controlled comparisons alone.
* [Danish mortality cohort, rank 89](https://pubmed.ncbi.nlm.nih.gov/25726514/). Subtraction gives 5.85 − 2.21 = 3.64 additional deaths per 10,000 person-years. Division gives a crude rate ratio of 2.65. The authors used Poisson regression with demographic and family covariates to estimate 2.07 (95% CI 1.70–2.50). The two ratios need not match. The aggregate rates cannot reproduce the adjusted model.
* [Dopamine imaging, rank 90, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2958516/#F3). All five plotted regression lines slope downward. The archived Results call the correlations negative but list positive Pearson coefficients of 0.35, 0.35, 0.32, 0.31 and 0.37 with wholly positive intervals. For the same paired observations and axis coding, a simple regression slope and Pearson correlation have the same sign. The manuscript therefore needs clarification. PMC identifies a correction in JAMA 302(13), page 1420 (October 7, 2009). We could not verify its contents. No signed values were reconstructed and the status of the corrected article remains open.

## Additional checks for ranks 51–75

These targeted calculations use published summary numbers. They are separate from the automated counts above and cannot check the underlying participant data.

* [DAT1 family study, rank 53](https://pubmed.ncbi.nlm.nih.gov/7717410/). For one degree of freedom, the upper-tail probability is `erfc(sqrt(chi_square / 2))`. The two reported statistics, 7.51 and 7.29, give 0.00614 and 0.00693. Both agree with the abstract after rounding. The second analysis retains the same 49 ADHD families.
* [Prospective substance outcomes, rank 55](https://pmc.ncbi.nlm.nih.gov/articles/PMC3180912/). The authors report that excluding Gignac et al. reduced the odds ratio for marijuana use disorder from 2.29 (95% CI 1.32–3.99) to 1.58 (1.16–2.14). Using `SE = ln(upper / lower) / 3.92` and a two-sided normal test on the log odds ratio gives approximate p-values of 0.00332 and 0.00341. Both round to the reported 0.003. The same rounded p-value masks a substantial difference in estimated magnitude. Odds ratios alone cannot give absolute risks.
* [DSM-IV subtype stability, rank 57](https://pmc.ncbi.nlm.nih.gov/articles/PMC3622557/). The review reports 59% meeting criteria for any subtype and 35% for the original subtype at follow-up. The 24 percentage point difference shows how the definition of persistence affects the summary. Follow-up periods varied from five to nine years.

## Checking two US survey estimates

When the same children and weights contribute to both estimates, the proportion ever diagnosed times the proportion still current among them equals the overall current proportion. We checked the Results sections manually, separately from the automated flags above.

* [2011 survey, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4473855/#T1) reports 11.0% ever diagnosed and 8.8% current. The Results give 82.3% current among those ever diagnosed. Multiplication gives 9.053%. Even the lower bounds for rounding to one decimal place give 10.95 × 82.25 / 100 = 9.006375%, above the upper rounding bound of 8.85%. But the table includes 76,015 respondents for ever diagnosed and 75,840 for current ADHD. The difference of 175 respondents is unweighted. Resolving this would require weighted totals by response status and the denominator used for 82.3%. The published figures alone do not establish an error.
* [2016 survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834391/) gives 9.4 × 89.4 / 100 = 8.4036%, consistent with 8.4%. This checks internal arithmetic only. The survey redesign and different age ranges preclude reading the difference between the two headline figures as a trend.

## Following influential claims into later papers

The [citation trace](impact_trace.csv) records 401 source and citing-paper pairs for three deliberately selected claims. Using structured reference IDs in archived PMC XML, we located linked body paragraphs and searched 165 characters before each citation for the source-specific number patterns in [impact.py](impact.py). Multiple references, unrelated numbers, missing cross-links and alternate phrasing limit this search. These are candidates, not counts of inaccurate citations.

| Original claim | Sample citers | With linked paragraphs | With number nearby |
|---|---:|---:|---:|
| [Persistence at 25](https://pubmed.ncbi.nlm.nih.gov/16420712/), 15% or 65% | 113 | 110 | 34 |
| [Peak cortical thickness](https://pubmed.ncbi.nlm.nih.gov/18024590/), three years | 63 | 58 | 3 |
| [Prevalence in youth](https://pubmed.ncbi.nlm.nih.gov/17541055/), 5.29% | 225 | 215 | 25 |

The [2006 persistence meta-analysis](https://pubmed.ncbi.nlm.nih.gov/16420712/) reports about 15% meeting full criteria at 25 and about 65% when partial remission is included. The second estimate includes the first group. A [2023 introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC9849696/) describes 65% as continuing to meet diagnostic criteria without specifying partial remission. A [different paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612406/) distinguishes persisting difficulties from full criteria. A [2024 introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099612/) cites the review alongside another reference for 15% complete remission. The 2006 estimate of 15% concerns persistent full diagnosis. This observation does not assess the other reference or invalidate the citing papers’ primary analyses. The frozen modern notice ledger lists no notices for these three citing records.

The [2007 imaging study](https://pubmed.ncbi.nlm.nih.gov/18024590/) compared 824 scans of 446 children. The difference of 10.5 minus 7.5 years describes the median age at which cortical points reached peak thickness. [One later account](https://pmc.ncbi.nlm.nih.gov/articles/PMC10525904/) retains this endpoint. The result cannot establish an individual child's overall developmental age.

The [5.29% estimate](https://pubmed.ncbi.nlm.nih.gov/17541055/) refers to children and adolescents. The [later 7.2% estimate](https://pubmed.ncbi.nlm.nih.gov/25733754/) comes from a different synthesis. A [time-trend analysis](https://pubmed.ncbi.nlm.nih.gov/24464188/) found no independent association with study year after adjustment. Subtracting these prevalence estimates cannot establish a rise in underlying prevalence.

## Reproduction

Run `python impact.py` from this directory with the cached historical MED metadata and modern sample XML described in [HISTORY.md](HISTORY.md). Then run `python -m unittest discover` and `python explorer.py`. The ranking and citation trace are generated. The interpretive notes are manually written.
