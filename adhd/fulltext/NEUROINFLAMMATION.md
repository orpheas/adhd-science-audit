# ADHD and neuroinflammation | 15 full texts

[Seven additional reviews, including postmortem brain tissue and inconsistent TNF-α summaries](INFLAMMATION_FOLLOWUP.md)

**The most consequential finding is weaker evidence for lower blood TNF-α in young people with ADHD.** A three-study meta-analysis reports p = 0.004 twice. Its own figure and our reconstruction give approximately 0.044. Removing any one study makes the confidence interval include zero. The direction stays the same. This changes confidence in one biomarker claim.

**Does ADHD involve inflammation in the brain?** This set cannot resolve that question. Human studies here measured blood, prenatal exposures or later symptoms. Blood markers can change for many reasons and cannot localize inflammation to the brain. The direct human [microglial PET paper](https://pubmed.ncbi.nlm.nih.gov/32439845/) was available only as a preview and is excluded. No finding here establishes falsification.

## Reconstructing the most consequential result

[Chang et al. 2021](https://www.nature.com/articles/s41398-021-01550-0) (76 citations) reports lower TNF-α in the abstract and Results, under “Youth with ADHD have lower TNF-α levels”. [Figure 3](https://www.nature.com/articles/s41398-021-01550-0/figures/3) gives Z = 2.01, two-sided p = 0.04. That Z alone implies p = 0.0444. We also recalculated from each row's two means, standard deviations and sample sizes, independent of the printed Z.

| Studies retained | Hedges’ g, control minus ADHD | 95% CI | Two-sided p |
|---|---:|---:|---:|
| All three, 257 participants | 0.324 | 0.008 to 0.639 | 0.0443 |
| Without Oades 2010 | 0.407 | −0.054 to 0.867 | 0.0835 |
| Without Verlaet 2019 | 0.424 | −0.130 to 0.978 | 0.1332 |
| Without Chang 2020 | 0.188 | −0.117 to 0.492 | 0.2270 |

The authors describe retesting significance after dropping each study and say the main results were unchanged. **That assurance cannot be extended to TNF-α.** Their detailed sensitivity discussion concerns cortisol, a separate outcome. The full TNF-α result still clears an unadjusted 0.05 threshold. Its direction survives every omission, and smaller samples increase uncertainty. A separate conservative check treating the four inflammatory markers as one family gives Bonferroni p ≈ 0.177. That choice is ours. IL-1β, IL-6 and IL-10 already missed 0.05 in the paper.

**Source check.** [Oades Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889842/#T3) gives 19 TNF-α observations per arm and control SD 0.72. Figure 3 uses 21 per arm and 0.68, which is the medicated group's SD in the source. Substitution gives g = 0.327, p = 0.0441, so this discrepancy cannot explain 0.004. The meta-analysis mentions contacting authors for additional data. We cannot establish why the inputs differ. Verlaet Table 4 agrees with the plotted means and SDs. Its adjusted analysis differs from pooling raw group summaries. The Chang 2020 row was taken only from the full 2021 figure. We could not independently verify it against the underlying 2020 paper.

**Method.** Inverse-variance random effects with DerSimonian–Laird between-study variance re-estimated on each omission, Hedges correction and normal intervals. This reproduces the figure's rounded effect, interval, Q = 2.65 and τ² = 0.02. Original analysis files were unavailable. [Full-resolution plot](https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41398-021-01550-0/MediaObjects/41398_2021_1550_Fig3_HTML.png) SHA-256 `9399af0aa18da6fef5658f1efbefc591beeb1b03b982ff3d2e347aeeadb2f34f`.

## What the other papers add

Citation counts are from the same Europe PMC snapshot. Each row describes the inference checked and its limits.

### Human blood measurements

| Paper | Full-text finding and audit judgment |
|---|---|
| [Oades 2010, group comparisons](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889842/) · 116 | Tables 1 and 3. Serum S100B did not differ significantly from controls. TNF-α means were 1.60 vs 1.69. The medicated children were older and formed a separate group. A treatment effect cannot be isolated. |
| [Oades 2010, symptoms](https://pmc.ncbi.nlm.nih.gov/articles/PMC2900218/) · 108 | The same 21 untreated children, 14 medicated children and 21 controls contribute to exploratory symptom analyses. IL-13 and IL-16 associations within this sample provide no independent replication of group differences. |
| [Verlaet 2019, accepted manuscript](https://repository.uantwerpen.be/docman/irua/cb5784/154919_2019_10_23.pdf) · 63 | Table 4 TNF F(1,120) = 0.993 reproduces p = 0.321. IgE F(1,97) = 0.779 and IgG F(1,111) = 0.182 imply p = 0.380 and 0.670, versus printed 0.015 and 0.016 if paired with those tests. The manuscript already reports both losing significance after correction. The discrepancy needs clarification and the final typeset table was unavailable. |
| [Wang 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8866486/) · 60 | Figure 5 reports lower TNF-α, the only group difference among ten cytokines. Table 1 shows ages 8.0 vs 10.0 years in 41 cases and 39 controls. Cross-sectional correlations with gut diversity cannot establish which process came first. |
| [Ferencova 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10380731/) · 65 | Tables 3–4 show **higher** TNF-α, 3.73 vs 2.22, 20 per group. Table 3 labels dispersion as SEM. Combining sex-specific means and SEMs gives overall SDs about 0.98 and 0.83, close to the printed overall ±0.98 and ±0.84. Confirm units before pooling. The direction is clear. Cutoffs optimized in this small sample need external validation. |
| [Aarsland 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4636001/) · 56 | Tables 1 and 3. Several adult serum metabolites were lower. The kynurenine/tryptophan ratio was similar (p = 0.46), with both age-stratified adjusted intervals crossing an odds ratio of one. Selective metabolite differences alone cannot establish central immune activation. |

### Developmental exposures and animal evidence

| Paper | Full-text finding and audit judgment |
|---|---|
| [Allred 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC6508968/) · 72 | Table 2 and Discussion. Among extremely preterm children, 40 higher-risk and 9 lower-risk associations across 945 overlapping comparisons give 5.19%. The authors recognize chance findings. The VEGF cluster (20/105) merits replication. Follow-up analyses focused on teacher ratings after inspecting the pattern across observers. |
| [Gustafsson 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7703804/) · 60 | Figure 1. Prenatal maternal markers predicted parent-rated symptoms (β = 0.53, 95% CI 0.154–0.905). Of 68 included via full-information estimation, 42 completed follow-up and 23 had teacher ratings. Some adjusted teacher models lost significance. The measured exposure was maternal and the outcome was symptoms. |
| [Kozłowska 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6820808/) · 54 | Rat strain comparisons show age-dependent serum and spleen differences. Prefrontal D2 and tyrosine hydroxylase staining assesses dopamine-related structures. Those images cannot establish microglial activation in people with ADHD. |

### Reviews and overlapping evidence

| Paper | Full-text finding and audit judgment |
|---|---|
| [Dunn 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6855401/) · 245 | Proposes a common inflammatory pathway for perinatal risks. Evidence for risk factors and evidence that neural inflammation mediates their effects are separate questions. The latter remains open. |
| [Anand 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5684106/) · 164 | Table 1 lists 35 ADHD participants as 24 untreated plus 14 medicated in entries 10 and 11. Both source papers give 21 + 14. The review explicitly recognizes the shared sample. Count these reports once when assessing independent support. |
| [Corona 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7690797/) · 126 | The neuroinflammation discussion acknowledges the inconclusive serum S100B result. Mechanistic arguments about microglia and oxidative stress go beyond that measurement. |
| [Saccaro 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8533349/) · 83 | Tables and discussion include both positive and null associations. Stress and anxiety could affect the measured markers, and the authors explicitly consider both causal directions. |
| [Alvarez-Arellano 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7070894/) · 52 | The proposed antioxidant pathway draws on experimental mechanisms. Establishing clinical benefit through reduced brain inflammation would require linked human treatment, biomarker and symptom evidence. |

## Selection and reproducibility

We used 50 Europe PMC citations as a practical cutoff for a focused title search. Of 159 records, 27 met the cutoff, one concerned caregivers and 11 lacked retrievable full text. We checked 14 PMC articles and one repository manuscript. Citation counts change, and title screening and access restrictions can miss relevant work. This targeted review is separate from the top 100 audit. It checks reported claims and summary data. It cannot authenticate individual measurements or rule out mechanisms in subgroups.

```
(TITLE:ADHD OR TITLE:"attention deficit" OR TITLE:"attention-deficit") AND SRC:MED AND (TITLE:neuroinflamm* OR TITLE:inflamm* OR TITLE:cytokin* OR TITLE:microgli* OR TITLE:interleukin* OR TITLE:immune OR TITLE:immunolog* OR TITLE:"C reactive protein" OR TITLE:"glial integrity" OR TITLE:TSPO OR TITLE:kynurenin*) sort_cited:y
```

[Selection log, source URLs and file hashes](inflammation_sources.csv) · [Verification script](inflammation_checks.py) · [Output](inflammation_checks.txt)

Europe PMC linked notices showed no correction, expression of concern or retraction for the included records at retrieval. Verlaet has a [linked comment](https://pubmed.ncbi.nlm.nih.gov/31055675/). We also checked the Chang publisher text against PMC. From this directory with Python and SciPy installed, run `python inflammation_checks.py` and `python -m unittest test_inflammation`.
