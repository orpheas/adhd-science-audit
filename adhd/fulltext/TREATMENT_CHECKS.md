# Short-term drug comparisons and eight-year outcomes

These checks use the full manuscripts and published aggregate results. Neither analysis reverses a primary conclusion. Neither can verify the underlying participant records.

## Rank 22 · Do the medication rankings follow from the comparisons?

[Cortese et al., Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109107/) · [Appendix, Tables S10, S15, S16 and S20](https://pmc-oa-opendata.s3.amazonaws.com/PMC6109107.1/mmc1.pdf) · [186 contrasts](medication_contrasts.csv) · [62 reported rankings](medication_ranks.csv) · [Calculation](medication_network.py)

We checked nine networks closest to 12 weeks. Each contrast compares the first drug with the second. Lower numbers favor the first drug on symptom scales and for discontinuation. Tolerability measures withdrawal due to adverse events. Acceptability measures withdrawal for any reason.

| Network | Comparisons | Highest reconstructed ranking | Reported SUCRA | Reconstructed |
|---|---:|---|---:|---:|
| Children, clinician ratings | 28 | Amphetamines | 92.2 | 92.0 |
| Children, teacher ratings | 15 | Methylphenidate | 81.9 | 82.1 |
| Children, parent ratings | 21 | Amphetamines | 98.8 | 98.8 |
| Adults, clinician ratings | 15 | Amphetamines | 98.2 | 98.3 |
| Adults, self-ratings | 21 | Guanfacine | 88.0 | 87.9 |
| Children, tolerability | 28 | Placebo | 88.4 | 88.3 |
| Adults, tolerability | 15 | Placebo | 96.0 | 96.1 |
| Children, acceptability | 28 | Clonidine | 72.2 | 72.7 |
| Adults, acceptability | 15 | Amphetamines | 97.0 | 97.2 |

The child groups include adolescents. A rank depends on which drugs and trials contributed to that network. In particular, amphetamines lack a teacher comparison. The adult self-rating ranking differs from the discussion’s description of amphetamines as best by both measures. The appendix lists a 17-person guanfacine crossover trial (Taylor 2001, printed p. 378). The self-rating difference between amphetamines and guanfacine is imprecise at 0.24 SD (−0.36 to 0.85). This secondary ranking cannot establish a different preferred drug.

For adults, the clinician-rated comparison of amphetamines with methylphenidate favors amphetamines in the main analysis (−0.29 SD, −0.54 to −0.05), after excluding high and unclear risk trials (−0.37, −0.67 to −0.08) and after excluding crossover trials (−0.34, −0.51 to −0.18). For children, excluding unfair dose comparisons gives −0.19 (−0.38 to 0.01), close to the main estimate of −0.24 (−0.44 to −0.05). The recommendation weighs efficacy alongside discontinuation. A single ranking cannot reproduce that clinical judgment.

### Calculation

For each network we fixed placebo at zero and looked for a set of drug effects whose differences fit all point estimates and confidence interval midpoints simultaneously. Each printed number was allowed half a unit in the second decimal place before converting odds ratios to logs. All nine systems were feasible. This tests internal consistency of the fitted output. It does not test agreement between direct and indirect trial evidence.

We estimated each standard error from the 95% interval width divided by 3.92 on the analysis scale. Under a normal approximation, the sum of pairwise probabilities of ranking ahead of a comparator gives expected wins. Mean rank equals the number of treatments minus expected wins. SUCRA (surface under the cumulative ranking curve) equals 100 times expected wins divided by the number of competitors. This needs no assumption of independence between pairwise estimates. The largest differences from Table S20 were 0.80 percentage points or less for SUCRA and under 0.10 places for mean rank. We did not refit the network from trial arms.

## Rank 46 · Do the MTA follow-up tables support the reported outcome counts?

[Molina et al., Statistical Approach and Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3063150/) · [65 model rows](mta_models.csv) · [Calculation](mta_models.py) · [Diagnosis counts and medication histories](COMPARISONS.md)

We checked 159 group, time and interaction statistics against a chi-square reference using the printed degrees of freedom. The tables label the columns F or chi-square and generally give one degree-of-freedom parameter. We allowed rounding in both statistic and probability and treated .0001 as a possible reporting floor. This is a consistency screen conditional on the reference distribution.

- **Random assignment.** Eight treatment-by-time interactions clear .025, as reported. They include earlier visits. The six endpoint-only group tests all miss .025. Table 1 displays 22 distinct group tests against 24 outcomes mentioned in the text. Several measures combine raters. The table does not supply every planned eight-year contrast, so it cannot independently verify every endpoint claim.
- **Symptom trajectories.** Table 2 reports eight-year contrasts for 12 of 22 outcomes (54.5%). Teacher academic performance has a class-by-time interaction but no listed endpoint contrast. Counting every interaction would change the numerator.
- **Comparison group.** Table 3 gives effect sizes for 19 of 21 outcomes (90.5% rounded to one decimal). Anxiety and driving incidents are the two exceptions. This comparison concerns initial ADHD status rather than randomized treatment.
- **One mismatch.** For Table 1 math achievement, 2.28 with six degrees of freedom gives p near .892. Three degrees of freedom, as used in nearby four-group comparisons, allow the printed .5156 after rounding. Either interpretation leaves the finding nonsignificant. The published value remains in the data file.

Run `python medication_network.py` and `python mta_models.py` with SciPy. The appendix SHA-256 is `756112ccd07867d30aaa7f4eafdccf7b51adece7b784ba5e0cd6e6a1d1320c6f`.

### Can the police and arrest percentages describe the same respondents?

**The direction of the comparison holds, but the exact percentages need clarification.** In [Molina et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3063150/), the Results section reports that 26.8% of the MTA group had been arrested at least once. This agrees with Table 3, where 19.8% had one arrest and 7.0% had two or more. Combining the four treatment arms in Table 1 gives a different result under ordinary counting assumptions.

| At least one event | Table 3 MTA | Possible MTA totals from Table 1 arms | From Table 2 trajectory classes | Table 3 local comparison group |
|---|---:|---:|---:|---:|
| Police contact | 49.9% | 50.36–52.32% | 50.23–54.36% | 17.2% |
| Arrest | 26.8% | 27.06–28.90% | 27.43–29.13% | 14.2% |

[Reproduce with Python](mta_contacts.py) by running `python mta_contacts.py`. For each outcome, we enumerated all positive denominators and integer counts compatible with both printed categories in each group. We allowed ±0.05 percentage points per entry, including ties. Each group can have its own denominator. The two categories must use the same respondents within a group, be mutually exclusive and use unweighted percentages. We then added counts across groups, allowing up to 436 participants in total. The ranges are extrema over feasible counts, not confidence intervals. Even allowing ±0.10 points on each Table 3 sum leaves a gap.

If we raise the cap to all 579 originally enrolled, neither Table 1 outcome matches both Table 3 categories simultaneously. Some Table 2 totals then match. Different samples, weighting or coding across tables could explain discrepancies. The authors describe parent reports and cumulative logit models. Those models cannot be reconstructed from these percentages.

The Table 3 note specifies Cohen’s h for proportions. For police contact the displayed percentages give h = .582 for exactly once, .313 for repeated contacts and .714 for any contact. The printed value is .47. For arrest the corresponding values are .227, .212 and .316, with .38 printed. A different contrast for the three-category outcome could account for these differences. Verifying the magnitudes requires endpoint-specific denominators, raw category counts and the contrast used.

The local comparison excludes 31 participants who met ADHD criteria at recruitment. This comparison concerns the cohorts. It does not show that a particular treatment caused later justice-system contact. Neither the Europe PMC record nor Crossref metadata identified a linked correction in this check.

## Rank 83 · What did the 72% long-term benefit figure measure?

[Shaw et al., Results and Figures 5–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3520745/#F5) · [Count reconstruction](shaw_outcomes.py)

**About 59% of results comparing treated and untreated groups favored treatment.** The review's 72% includes comparisons with the same participants before treatment. The difference matters because changes over time can have other causes. Neither percentage gives an individual patient's chance of improvement.

| Comparator | Improvement | Stability counted as benefit | No difference | Poorer result | Favorable share |
|---|---:|---:|---:|---:|---:|
| Untreated participants | 29 | — | 19 | 1 | 29/49 (59%) |
| Before treatment | 17 | 9 | — | 1 | 26/27 (96%) |
| Combined | 46 | 9 | 19 | 2 | 55/76 (72%) |

**How the counts were recovered.** The percentages 38%, 22%, 12% and 25% of 76 each identify one integer under nearest-percent rounding. The Results describe one poorer result in each comparison. Each is 1.32% of 76, so the two printed 1.5% labels are approximate. We followed the review's explicit classification of the cocaine result as unfavorable, although a later sentence is ambiguous about which group did worse. Reversing this one result would give 30/49 (61%). Counting improvement alone across both designs gives 46/76 (61%).

The review says none of the studies reporting stability included an untreated group. Its interpretation assumes that participants would otherwise have deteriorated. The 48 studies contributed 76 results, and four studies contributed both favorable and unfavorable or null results. The percentages weight reported outcomes equally. The review does not supply enough information to estimate a pooled causal effect or account for all dependence among outcomes.

### Does the regional comparison hold up?

The post hoc analysis in Figure 7 counts 6/7 favorable results in Europe and 11/22 in Canada and the US. The caption refers to studies, while these percentages describe outcomes. The figure lists 14 studies reporting benefit and 10 reporting no benefit, with one study contributing both. That implies 23 distinct studies for 29 outcomes.

Applying the printed Figure 6 percentages to these 29 outcomes yields three possible allocations. All give 12/18 favorable results for drug use or addictive behavior, 1/3 for occupation, and 4/8 across antisocial behavior and service use. Four European successes involved drug use or addictive behavior. The single European unfavorable or null result could fall on either side of that split.

| Location of that result | Drug or addictive behavior, Europe vs Northern America | Other three domains, Europe vs Northern America |
|---|---|---|
| Drug or addictive behavior | 4/5 vs 8/13 | 2/2 vs 3/9 |
| Other three domains | 4/4 vs 8/14 | 2/3 vs 3/8 |

The European share stays higher after this split. Evidence for a general regional difference remains weak. Even treating the 29 outcomes as independent, an illustrative two-sided Fisher test gives p = .187. Study overlap limits the test, and the four domains were selected after inspecting the results. The authors also discuss study design differences. The counts cannot establish a geographic difference in treatment effectiveness.

Run `python shaw_outcomes.py` with SciPy to enumerate the tables. The [supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC3520745/#S1) cover search methods and treatment types. Neither provides the outcome-by-study data needed for an analysis accounting for clustering. Europe PMC and Crossref returned no linked correction for the review in this check.
