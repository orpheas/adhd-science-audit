# ADHD medications | Trial-to-guideline audit

**Five selected estimates in NICE's 2018 review reproduced from the printed inputs.** Four short-term symptom estimates favored medication over placebo. For children who stopped treatment because of adverse events, the estimate was too imprecise to establish a difference. We found a trial identifier mismatch, a dose average we could not reconstruct, and differences in how one pediatric trial was summarized. None of these checks shows that the direction of the selected efficacy results reverses.

## What we checked

We selected four stimulant trials common to [NICE NG87 evidence review C](https://www.nice.org.uk/guidance/ng87/evidence/c-pharmacological-efficacy-and-sequencing-pdf-4783686303) and [Cortese et al. (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6109107/), then included all rows needed to reproduce the selected NICE comparisons. These are separate reviews with overlapping trials. The four were chosen for coverage of both age groups and drugs, without ranking all trials by influence. We used review PDFs, registry records and primary publication abstracts. We did not refit the full Cortese network or obtain individual participant data.

| NICE figure and PDF page | Outcome and population | Trials | Recalculated estimate (95% CI) |
|---|---|---:|---|
| 52, p539 | Pediatric lisdexamfetamine, ADHD-RS change at 7 weeks | 1 | −18.60 points (−20.98 to −16.22) |
| 56, p540 | Pediatric lisdexamfetamine, discontinuation for adverse events at 4–7 weeks | 2 | Risk ratio 2.44 (0.43 to 13.73) |
| 186, p570 | Adult methylphenidate, symptom change under 3 months | 5 | −0.40 SD (−0.50 to −0.29) |
| 186, p570 | Adult methylphenidate, final symptom scores under 3 months | 2 | −0.91 SD (−1.28 to −0.53) |
| 208, p574 | Adult lisdexamfetamine, ADHD-RS change at 4–10 weeks | 3 | −10.51 points (−12.71 to −8.31) |

All comparisons are against placebo. Lower symptom scores favor medication. Point changes and standardized differences use different units. Figure 186's final-score subgroup had substantial heterogeneity (I² 84%) and only 124 participants. Figure 56 had 25/331 withdrawals on medication and 5/183 on placebo. Its wide interval includes both a decrease and an increase in risk.

## Evidence trail and checks

**1. Pediatric lisdexamfetamine — registry link.** The [Cortese appendix](https://pmc-oa-opendata.s3.amazonaws.com/PMC6109107.1/mmc1.pdf) lists Biederman 2007 as NRP104-301 with [NCT00248092](https://clinicaltrials.gov/study/NCT00248092) on printed pp241 and 394. That record describes an adult abuse-potential study, NRP104.A03. [NCT00556296](https://clinicaltrials.gov/study/NCT00556296) identifies NRP104.301, ages 6–12, and directly links the [primary paper](https://pubmed.ncbi.nlm.nih.gov/17577466/). The correct ID also appears within a secondary citation on p241. The matching registry record was first posted in November 2007, after completion in September 2005, so it cannot by itself establish prospective specification. The appendix cites clinical study reports as well. There is no evidence here that the adult data entered the pediatric analysis.

NICE p288 groups Childress 2014 with Biederman 2007. Figure 56 labels the 290-person row Childress. Counting both publications as separate trials would double-count participants. The primary abstract reports 290 randomized and 230 completing. The registry lists 297 enrolled, a different milestone.

**2. Pediatric lisdexamfetamine and methylphenidate — precision.** [Coghill 2013](https://pubmed.ncbi.nlm.nih.gov/23332456/) appears on Cortese appendix p243 as SPD489-325. [The registry](https://clinicaltrials.gov/study/NCT00763971?tab=results) reports adjusted mean changes of −24.3, −18.7 and −5.7 for lisdexamfetamine, methylphenidate and placebo. Subtraction gives −18.6 and −13.0 versus placebo, matching both published contrasts. Of 336 randomized, 196 completed.

| Population | Lisdexamfetamine | Methylphenidate | Placebo |
|---|---:|---:|---:|
| Started | 113 | 112 | 111 |
| Registry primary outcome | 98 | 103 | 104 |
| Completed | 80 | 74 | 42 |

Figure 52 uses 113 and 111 with SDs 10.73 and 7.13. Its independent-arm calculation gives a narrower interval than the paper and registry's ANCOVA interval of **−21.5 to −15.7**. The different methods and populations preclude attributing the gap to sample size alone. For the trial's own adjusted result, use the ANCOVA interval. Figure 57 lists 113 for methylphenidate and 111 for lisdexamfetamine, which match none of the paired counts above. Its caption gives a 0–72 scale, while the registered ADHD-RS-IV range is 0–54. The original extraction worksheet would help resolve these differences.

**3. Adult lisdexamfetamine — combined doses.** [Adler 2008](https://pubmed.ncbi.nlm.nih.gov/19012818/) matches [NCT00334880](https://clinicaltrials.gov/study/NCT00334880) and Cortese appendix p236. The paper and NICE p255 give changes of −16.2, −17.4 and −18.6 in 119, 117 and 122 adults. The sample-size-weighted mean is −17.410, versus −17.62 in Figure 208. Rounding each mean to one decimal cannot alone explain this gap. A separately adjusted analysis could yield a different value. Replacing just that mean while holding the printed SD and sample size fixed moves the pooled estimate from −10.51 to **−10.40 (−12.60 to −8.20)**. This is a sensitivity analysis, not a proposed correction.

**4. Adult methylphenidate — consistency of direction.** [Medori 2008](https://pubmed.ncbi.nlm.nih.gov/18206857/) matches [NCT00246220](https://clinicaltrials.gov/study/NCT00246220) and Cortese appendix p255. The abstract reports changes of −10.6, −11.5 and −13.7 versus −7.6 for placebo. NICE Figure 186 uses −11.94 versus −7.6, giving −0.42 SD. We verified the forest-plot calculation. The abstract alone cannot establish the exact combined-arm SD or mean.

## How the reviews compare

For adult methylphenidate, Cortese appendix Table S12 (pp459–460) reports a direct clinician-rated estimate of −0.49 SD (−0.62 to −0.36). Main Table 1 gives a network estimate of −0.49 (−0.64 to −0.35). For pediatric amphetamines, the corresponding estimates are −1.04 (−1.32 to −0.76) and −1.02 (−1.19 to −0.85). These are transcribed comparisons. The Cortese review groups drugs by class and selects outcomes closest to 12 weeks. NICE separates some formulations, drugs and outcome types. The results cannot be treated as independent replications or used here to rank drugs.

## Reproduce

From this directory with Python 3.12, run the following commands. The first two work offline. The third refreshes registry and publication metadata for comparison with the saved snapshot.

```sh
python reproduce.py | diff -u output.txt -
python -m unittest discover
python sources.py > refreshed.json
diff -u sources.json refreshed.json
```

[Calculations](reproduce.py) use manually transcribed forest-plot inputs, inverse-variance fixed effects, Hedges' g with RevMan variance 1/n + 1/m + g²/[2(n+m−3.94)], and a Mantel–Haenszel random-effects risk ratio for withdrawals. [Output](output.txt) includes Cochran's Q. [Source snapshot](sources.json) retrieved 2026-12-20. Europe PMC linked three comments for Cortese and no linked correction or retraction for the five primary records checked, including the review. Unindexed notices and subsequent revisions remain possible.

PDF SHA-256 digests for the versions checked

- NICE review C `15472c6761fe1191feacf34b74dbc1907d8a19736e31bd926b7567d6f0ff44c7`
- Cortese appendix `756112ccd07867d30aaa7f4eafdccf7b51adece7b784ba5e0cd6e6a1d1320c6f`

This audit addresses selected short-term reporting and arithmetic. It does not settle long-term benefit, safety, publication bias or treatment choice.
