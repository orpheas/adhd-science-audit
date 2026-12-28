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
