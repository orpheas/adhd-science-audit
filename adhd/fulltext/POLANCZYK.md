# Rank 2 · How well does the 5.29% worldwide estimate hold up?

[Polanczyk et al. (2007), American Journal of Psychiatry 164, 942–948](https://doi.org/10.1176/ajp.2007.164.6.942) · [Calculations](polanczyk.py) · [Full-text register](fulltext_evidence.csv)

**The article and its graph agree on the pooled estimate. The regional comparisons are less stable.** The review pooled surveys of children and adolescents aged 18 or younger, using several diagnostic systems, informants and impairment requirements. The reported 95% confidence interval of 5.01–5.56% describes uncertainty about the pooled estimate. It does not predict where the rate in a particular country should fall.

## What changes with adjustment?

We extracted the interval endpoints in Figure 2 directly from the PDF drawing commands and calculated their midpoints on the 0–20% axis. Values below are approximate. The plotted worldwide interval starts at about 5.02%, within one hundredth of a percentage point of the text.

| Region | Studies | Unadjusted plot midpoint | Plotted interval | Adjusted comparison with North America, Table 2 |
|---|---:|---:|---:|---|
| Africa | 4 | 8.51% | 0.22–16.80% | Lower, p = .03 |
| Middle East | 4 | 2.41% | 0.67–4.16% | Lower, p = .01 |
| Oceania | 6 | 4.57% | 1.31–7.82% | p = .45 |
| South America | 9 | 11.80% | 4.96–18.63% | p = .83 |
| Asia | 15 | 3.70% | 2.72–4.68% | p = .85 |
| North America | 32 | 6.25% | 5.77–6.74% | Reference |
| Europe | 32 | 4.65% | 3.98–5.31% | p = .40 |
| Worldwide | 102 | 5.29% | 5.02–5.56% | — |

Africa’s unadjusted midpoint is about 2.26 percentage points higher than North America’s. The authors report a lower adjusted estimate. Different methods across regions can reverse a comparison. With four African studies and such a wide interval, the unadjusted midpoint alone is weak evidence for any regional ranking. The paper explicitly cautions about both regions represented by four studies.

Three further checks matter for interpreting the geographic claim.

* The univariate geography test gives p = .009. In a separate model that selected methodological variables before entering geography, the authors report no significant geographic association (pp. 945–946). They give no coefficients for that analysis. The North America–Europe comparison alone changes from p = .40 to .61 when restricted to those regions. Neither test establishes equivalence.
* Treating the six comparisons with North America as one family, Holm adjustment of the **printed** p values gives .06 for the Middle East and .15 for Africa. This is our sensitivity analysis. A value printed as .01 could be below .00833 before rounding and pass the first Holm threshold. We cannot conclude definitively that both results fail.
* Table 1 covers 92 studies for impairment and 93 for informant. Between 83 and 92 can have both fields observed. The exact model sample cannot be inferred without the missingness pattern and handling rules. Age and sex were excluded from the final model because fewer than half of studies reported stratified results.

## Can we reconstruct the underlying sample?

Figure 1 begins with 6,478 + 2,627 = 9,105 abstracts. The authors report 304 second-stage abstracts. The two full-text branches contain 239 and 64 articles. They account for 303 articles, of which 160 + 41 = 201 were excluded and 79 + 23 = 102 included. The 204 exclusion reasons can overlap, as specified in the figure. The region, setting, diagnostic system and evaluation-stage counts each total 102.

The [2014 update at rank 14](https://pmc.ncbi.nlm.nih.gov/articles/PMC4817588/) reports 81 eligible studies unique to this review and 21 shared with Willcutt, independently reconciling the inventory count. This overlap also means the later synthesis reuses the original evidence.

The supplied seven-page article does not list the 102 selected rates, sampling variances and covariate rows. Its original university link for the reviewed references returned a missing page. We could not independently total the 171,756 participants, refit the pooled prevalence, repeat the influence analysis or verify the change in sign after adjustment. The authors report substantial heterogeneity (Q test p < .001).

## Citation and verification

The [later African review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7071561/#CR45) correctly rounds 5.29% to 5.3%. Its 7.47% estimate includes nine population studies and three clinical samples. The original worldwide review excluded clinical samples. The two point estimates cannot by themselves establish a geographic difference.

Run `python polanczyk.py paper.pdf` with PyMuPDF on the registered PDF. [Linked notice checks](check_notice_links.py) found no correction, retraction or expression of concern in PubMed, Europe PMC or Crossref. PubMed links [two](https://pubmed.ncbi.nlm.nih.gov/17541041/) [comments](https://pubmed.ncbi.nlm.nih.gov/17898357/). The supplied PDF remains private. No anomaly has independent cross-model confirmation.

### Secondary leads and detector ideas

Distinguish unadjusted plot values from regression coefficients. Track the reference group, available covariates and analysis population. Before flagging a study-count discrepancy, check whether a single article could have several exclusion reasons.

### Verification output

```text
Abstracts, full texts, exclusions, inclusions 9105 303 201 102
Non-exclusive reasons 204
regions 102
sample 102
diagnosis 102
stages 102
impairment 92
informants 93
Complete rows with both factors 83 92
Six contrasts, adjusted p from printed values {'Africa': 0.15, 'Middle East': 0.06, 'Oceania': 1.0, 'South America': 1.0, 'Asia': 1.0, 'Europe': 1.0}
Male               8.11  10.08  12.04
Female             3.43   4.13   4.84
Children           4.62   6.48   8.35
Adolescents        2.04   2.75   3.45
Africa             0.22   8.51  16.80
Middle East        0.67   2.41   4.16
Oceania            1.31   4.57   7.82
South America      4.96  11.80  18.63
Asia               2.72   3.70   4.68
North America      5.77   6.25   6.74
Europe             3.98   4.65   5.31
Worldwide          5.02   5.29   5.56
```
