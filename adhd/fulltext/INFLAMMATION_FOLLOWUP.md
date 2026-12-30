# ADHD and inflammation | Seven additional full texts

**Two results need clarification before reuse.** In a postmortem study we could not verify the three reported microglial associations from the published supplement. In a separate pediatric study, both groups' blood TNF-α summaries are mathematically inconsistent. These are reporting and reproducibility issues. Neither demonstrates falsification or determines whether ADHD involves neuroinflammation.

## Human brain tissue | Three reported sites missing from the downloaded results

[Meijer et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12508121/) studied postmortem tissue from 58 caudate and 55 anterior cingulate donors, with overlap between regions. They inferred cell types from bulk tissue. Estimated cell proportions did not differ significantly by diagnosis. They reported three ADHD-associated DNA methylation sites attributed to caudate microglia using interaction models. Methylation is distinct from a measurement of active inflammation.

1. [Publisher Table 2](https://www.nature.com/articles/s41598-025-18724-1/tables/2) labels the adjusted value for DGAT1 site cg07086847 as −0.0111. A false discovery rate cannot be negative. The displayed estimate divided by its standard error gives 0.642, inconsistent with the very small printed p value under a standard coefficient test. A column mix-up is plausible. Reassigning values without the source output would be speculative.
2. [Supplementary file 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12508121.1/41598_2025_18724_MOESM7_ESM.txt) identifies itself as caudate microglia in its row names. The [publisher copy](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41598-025-18724-1/MediaObjects/41598_2025_18724_MOESM7_ESM.txt) and PMC copy matched byte for byte. Of 2,923 lines after the header, 2,918 have the expected row prefix and field count, covering 2,847 distinct site IDs. Line 2,849 is malformed, followed by repeated records. None of cg07086847, cg15547344 or cg00508479 occurs anywhere in either download.

**What changes?** Treat the three signals as unverified. A damaged export could explain the missing rows. Their absence cannot establish that the original analysis was wrong. Verification requires a complete interaction-results file with corrected column labels or a fresh analysis. The article points to [NIMH collection 3151](https://nda.nih.gov/edit_collection.html?id=3151), experiment 2443. We did not access individual-level data.

## Pediatric blood measurements | Impossible TNF-α summaries

[Elsadek et al. 2020, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8078629/) compares 80 children per group. These are the values in the PMC full-text XML, in pg/mL. We could not obtain the typeset PDF to distinguish a conversion problem from a manuscript error.

| Group | Printed range | Printed mean | Lowest feasible mean allowing rounding | Median | Printed quartile endpoints |
|---|---|---:|---:|---:|---|
| ADHD | 1.14–6.64 | 1.13 | 1.204 | 1.24 | 5–8.7 |
| Control | 1.48–7.65 | 1.18 | 1.552 | 1.74 | 4–7.8 |

Even placing 79 children at the minimum and one at the maximum gives a mean above the reported value. We allowed each range endpoint to round up by 0.005. Both first quartiles exceed the medians and both third quartiles exceed the maxima.

**What changes?** Withhold both TNF-α rows from quantitative pooling pending corrected summaries. The authors used a Mann–Whitney test and reported p = 0.34. The individual ranks are unavailable, so the correct test result and direction remain unresolved. This does not overturn their separate IL-6 finding. Elsadek was not one of the three inputs in [our earlier reconstruction](NEUROINFLAMMATION.md). [Misiak 2022](https://pubmed.ncbi.nlm.nih.gov/35660454/) cites this study. We could not establish whether those numbers entered its pooled estimates.

## Five further checks

| Full text | Finding and interpretation |
|---|---|
| [Chang JP 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6864068/) · 67 citations | EPA trial, Table 2. Changes in hs-CRP did not differ from placebo (43 vs 37, p = 0.747). The attention findings in the low baseline EPA subgroup therefore provide no evidence of mediation through this marker. The authors acknowledge uncorrected multiple comparisons. |
| [Kumperscak 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7092625/) · 60 | Probiotic trial, Table 3. TNF-α fell by 4.2 vs 4.0 pg/mL. Within-arm p values of 0.046 and 0.103 can give a misleading impression of a treatment effect. The direct comparison gave p = 0.796. The authors explicitly report no significant between-arm cytokine changes. |
| [Chudal 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7024691/) · 30 | In 1,079 matched pairs, early gestational CRP showed no clear association with offspring ADHD (Table 3, adjusted OR 1.05, 95% CI 0.96–1.15). Different markers, timing and outcome definitions limit comparisons with the smaller late-pregnancy symptom study. |
| [Chang SJ 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9316989/) · 17 | Figure 3 and Results. No overall TNF-α difference across four ADHD/allergy groups (p = 0.100). The printed F subscript “3219” is ambiguous. Interpreting it as 3,219 degrees of freedom conflicts with 187 participants. A four-group model with age and sex gives 181 residual degrees of freedom with complete data. Either reading leaves TNF-α nonsignificant. IL-17 F = 0.85 gives p ≈ 0.47 under either reading versus 0.247 printed, also nonsignificant. |
| [Gustafsson 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9353213/) · 10 | Among 68 pregnant participants, heightened ADHD symptoms tracked higher TNF-α. Table 3 gives β = 0.35, SE = 0.13, p = 0.01 while Results says p < 0.001. The ratio ≈ 2.69 fits the table more closely. The direction is unchanged. This measures pregnant adults' own symptoms, a different question from childhood ADHD. |

## Audit trail

This targeted extension adds two papers above the original 50-citation cutoff and five lower-cited papers selected for relevance to TNF-α, prenatal exposure or human brain tissue. Meijer had 8 citations and Elsadek 31 in this snapshot. We screened Europe PMC titles and abstracts for retrieval only. All seven judgments used full articles. No linked correction, retraction or expression of concern appeared in their Europe PMC core records. The query returned 151 records and this selection is not exhaustive.

```
(TITLE:ADHD OR TITLE:"attention deficit" OR TITLE:"attention-deficit") AND SRC:MED AND (ABSTRACT:"TNF" OR ABSTRACT:"tumor necrosis" OR ABSTRACT:"tumour necrosis" OR ABSTRACT:microglia* OR ABSTRACT:TSPO OR ABSTRACT:"brain inflammation" OR ABSTRACT:"neuroinflammation" OR ABSTRACT:"C-reactive protein") sort_cited:y
```

[Sources and hashes](inflammation_extension.csv) · [Checks](inflammation_extension.py) · [Results](inflammation_extension.txt)

Run `python inflammation_extension.py --verify` with SciPy to recompute the table checks, verify the source hashes and inspect both supplemental downloads. Omit the flag for offline arithmetic.
