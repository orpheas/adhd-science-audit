# Rank 8 · One MTA endpoint points the other way

[1999 trial, Tables 4–5](https://escolasaude.sergas.es/Docs/EGSPC/pilula/01_Intro_TDAH/resources/mta_1999a.pdf#page=8) · [Calculations](mta_endpoints.py) · [Eight-year follow-up](TREATMENT_CHECKS.md)

**Verify the combined-treatment mean before pooling this outcome.** On page 1080 the printed parent rating of hyperactivity/impulsivity falls from 1.91 to **1.85** in the combined arm. At 14 months medication management alone scores 0.91, behavioral treatment 1.24 and community care 1.35. Lower scores mean fewer symptoms. The combined arm therefore appears worst on this measure. Its baseline means were similar to those of the other arms (1.89–1.95).

Table 5 (pp. 1082–83) reports a different pattern. The estimated time trends for those four arms in the same order are −0.176, −0.165, −0.104 and −0.092. The authors report combined treatment superior to behavioral and community care (both p=.001), with no significant difference from medication management. We checked the rendered cells on both halves of Table 5 and the printed 1.85 in Table 4.

## Is this a general pattern?

Differences below subtract the comparator from combined treatment. Negative values favor combined treatment. Brackets give approximate unadjusted 95% Welch intervals using the reported means, SDs and available sample sizes. Run `python mta_endpoints.py` for all 20 contrasts including medication alone against behavioral and community care.

| 14-month rating | vs medication | vs behavioral | vs community |
|---|---:|---:|---:|
| Teacher inattention | +0.01 [−0.18, +0.20] | −0.35 [−0.54, −0.16] | −0.36 [−0.55, −0.17] |
| Parent inattention | −0.10 [−0.27, +0.07] | −0.38 [−0.54, −0.22] | −0.47 [−0.63, −0.31] |
| Teacher hyperactivity/impulsivity | −0.07 [−0.24, +0.10] | −0.35 [−0.53, −0.17] | −0.50 [−0.69, −0.31] |
| Parent hyperactivity/impulsivity | **+0.94 [+0.78, +1.10]** | **+0.61 [+0.45, +0.77]** | **+0.50 [+0.34, +0.66]** |

Medication alone scores lower than behavioral and community care on all four measures. The anomalous row affects how readers interpret one endpoint. The trial modeled repeated assessments using log time and accounted for site. These cross-sectional comparisons cannot reproduce that analysis. The intervals assume independent participants and omit multiplicity corrections.

A printing error is plausible. The same table lists a fractional sample size [0.92] for teacher-rated ODD aggression at baseline in the medication arm. The Europe PMC and Crossref records checked for [the trial](https://doi.org/10.1001/archpsyc.56.12.1073) supplied no linked correction resolving the value. Confirming it requires a corrected table or the participant ratings for the 133 combined-arm respondents. We left the printed number unchanged. This discrepancy alone establishes neither falsification nor a reversal of the overall trial conclusion.

## Can a second analysis of the same children explain the discrepancy?

**A later MTA figure makes a reporting error more plausible.** [Fernández de la Cruz et al. (2015), Methods and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4284308/#fig2) split the cohort by baseline irritability. They plot parent ratings across all 18 SNAP symptoms. The [MTA scale description](https://pmc.ncbi.nlm.nih.gov/articles/PMC3587666/) specifies nine items per domain, each scored 0–3. With the same respondents and equal weighting, the overall score must be the average of the two domain means. It must also lie between the high- and low-irritability means, whatever the subgroup sizes.

| 14-month arm | Mean implied by Table 4 | Figure 2 low to high irritability, approximate | Within range? |
|---|---:|---:|---|
| Combined | (1.02 + 1.85) / 2 = 1.435 | 0.78–1.07 | **No** |
| Medication | 1.015 | 0.87–1.09 | Yes |
| Behavioral | 1.320 | 1.22–1.40 | Yes |
| Community | 1.420 | 1.24–1.52 | Yes |

**Sensitivity to reading the plot.** Moving each marker and both axis anchors independently by up to three pixels raises the combined upper bound to 1.103. Even ten pixels gives only 1.176, below the smallest mean consistent with rounding (1.430). Under the three-pixel allowance, if the graph shows raw means for a subset of the 133 respondents, at least 23 would have to be absent even if every omitted child scored the maximum of 3. This is a hypothetical lower bound. We found no evidence that 23 children were actually omitted.

**What remains uncertain.** Both Table 4 parent rows list 133 combined-arm ratings. Equal counts cannot establish identical participants or item-level missingness. The later graph lacks endpoint denominators by subgroup. Adjusted predictions or a different analysis sample could break the averaging identity. The later paper’s Table 3 also favors combined treatment over community care on total parent-rated symptoms (coefficient −0.50, 95% CI −0.65 to −0.36). This reuses the same trial. It cannot supply an exact replacement value or independently replicate efficacy. Keep the 1.85 cell out of quantitative pooling pending verification.

Run [mta_figure.py](mta_figure.py) with Python and SciPy. The script records visually read coordinates from the [743 × 928 figure](https://pmc-oa-opendata.s3.amazonaws.com/PMC4284308.1/gr2.jpg) and checks the extreme combinations. SHA-256 for the figure is `b955513a2284769cc2c8a3e4461636d7cfe2f8831a183c9cbd66edaa8cf3d18c`. The [full text XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC4284308.1/PMC4284308.1.xml) has SHA-256 `bc24c8bb41cb5a357c02c3dc179e94881da837767ad965b5982ab8e515f9800d`.

## Rank 18 · What the 2015 primer actually reports

[Faraone et al., pp. 1 and 12](https://sebastiaandovis.com/wp-content/uploads/2015/11/Faraone-et-al-2015-ADHD.pdf) · [Original prevalence analysis](POLANCZYK.md)

The primer summarizes earlier studies. Its prevalence estimate of 5.3% for children and adolescents rounds the 5.29% in the Results of rank 2. Both texts give 5.01–5.56% as the 95% interval. Our earlier reading of the plotted lower limit was approximately 5.02%. The text resolves that rounding difference.

A [later article, first paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC10065098/#B1) cites both papers for 5.3% with an interval of **2.6–4.5%**. That interval excludes the estimate and appears in neither cited passage. The discrepancy is downstream. It leaves the original estimate intact.

On p. 12 the primer ties continued medication use and partial mediation to the **two-year** MTA follow-up. Reference 150 identifies the 24-month paper. We verified the citation and time window only. The original 14-month randomization does not randomize subsequent adherence. The [eight-year analysis](TREATMENT_CHECKS.md) addresses a different question and cannot establish the causal effect of continuing medication.
