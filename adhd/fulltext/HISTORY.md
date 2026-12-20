# ADHD research before 2020

[Most cited papers and citation tracing](IMPACT.md)

The [explorer](explorer.html) opens on **10,555 distinct PubMed IDs from 1971–2019** cited in the 1,926-paper full-text sample. Search by author, title, journal, PubMed ID or citing PMC ID. Select a decade to narrow the year menu. Open a record to see the original PubMed link, papers citing it in our sample, available checks and any notices retrieved. The second view contains older trial comparisons. The third preserves the 2020–2025 audit.

## How to read the index

The [index](history.csv) comes from structured reference lists. A citation counted once per citing paper. Multiple publications may describe one trial. We matched titles mentioning ADHD, AD/HD, attention deficit, hyperkinetic syndrome, hyperkinetic reaction, hyperkinetic disorder, hyperactive children and related expressions including minimal brain dysfunction. Older terms covered different patient groups. Indexing these records does not retrospectively diagnose participants.

Reference years and titles are the most frequently observed combination of year, title, first surname and journal per PMID. Bibliographic errors and differences between online and print years can occur. One PMID also occurs in the modern sample. Citation counts describe this local sample, not worldwide influence or study quality. This approach favors widely cited records and misses papers without usable structured citations or identifiers.

## What older studies add

- [A 1971 paper on blood serotonin in hyperactive children](https://pubmed.ncbi.nlm.nih.gov/5577198/) is the earliest indexed reference. The start date reflects the search and available citations.
- [The 1999 MTA trial](https://pubmed.ncbi.nlm.nih.gov/10591283/) compared treatment strategies for 14 months. For how later treatment changes affect interpretation, see the [MTA follow-up audit](../mta/README.md).
- [The 2005 WHO adult screening study](https://pubmed.ncbi.nlm.nih.gov/15841682/) found that in its calibration sample, the six-item unweighted screener had higher sensitivity than the 18-item unweighted version (68.7% vs 56.3%). This comparison cannot establish performance in every setting.
- [The 2007 prevalence review](https://pubmed.ncbi.nlm.nih.gov/17541055/) appears in 225 of the sampled papers. Its pooled estimate of 5.29% varied with diagnostic criteria, informants and impairment requirements. Those differences matter when comparing eras.

## Trial calculations

[263 continuous outcome rows](forest.csv) from 185 figures in [NICE NG87 evidence review C](https://www.nice.org.uk/guidance/ng87/evidence/c-pharmacological-efficacy-and-sequencing-pdf-4783686303) reproduced within 0.005 of each printed estimate and both 95% confidence limits. There were 213 mean differences and 50 standardized mean differences. Study labels span 1980–2017. Labels can combine reports and one study can appear under many outcomes. This check covers arithmetic using the displayed inputs. It cannot establish that the review selected the right inputs, handled dependent arms correctly or that a treatment works.

For example, Figure 21 on PDF page 533 reports a parent-rated hyperactivity comparison labelled Conners 1980. Means of 0.46 and 0.75, SDs of 0.23 and 0.36, and 19 per group give Hedges' g of −0.940 (95% CI −1.614 to −0.266), matching the plot. See [formulas](../medication/reproduce.py). The parser reads complete single-line two-arm mean/SD/count rows with identifiable years on pages 529–594. It skips binary and pooled estimates. The displayed drug headings come from PDF text, with two methylphenidate typos normalized. Check the original figure for the comparison direction and scale.

### Event counts and pooled results

The [event checks](binary.csv) add 145 rows across 80 figures, comprising 73 risk ratios, 55 Peto odds ratios and 17 risk differences. The [pooled checks](pooled.csv) reconstruct 52 multi-row totals where both arm totals match the extracted inputs. All estimates and both 95% confidence limits agreed within 0.005. These are selected machine-readable comparisons in review C, pages 529–594. They are neither independent trials nor a complete set of review outcomes.

[Calculations](binary.py) use log risk ratios with a half-cell correction for zero events, Peto observed minus expected events divided by hypergeometric variance, and absolute risk differences with corrected variance at boundary counts. Pooling follows the displayed fixed or random model. Fixed risk ratios use Mantel–Haenszel weights. Random models use DerSimonian–Laird variance with the Mantel–Haenszel centre for risk-ratio heterogeneity. Other pools use inverse variance. Risk differences were checked individually only.

[Omitting each row in turn](sensitivity.csv) produced 130 recalculations. In 15 of 37 two-row pools, one or more omissions changed whether the interval included no effect. Ten originally excluded no effect and five originally included it. None of the 15 larger pools changed status. A row can represent multiple publications. Loss of precision, different populations, and changes in estimated heterogeneity can all affect these results. This exploratory check cannot establish bias or identify a faulty trial.

For example, Figure 64 on page 542 pooled two atomoxetine response comparisons with different response criteria. The risk ratio was 3.91 (1.54–9.89). Arnold 2006 alone gave 2.25 (0.87–5.83) and Geller 2007 alone gave 5.82 (3.25–10.43). Both point estimates favor response on atomoxetine. Only the smaller comparison includes 1.

### Sensitivity to model choice

The [model ledger](models.csv) compares 49 reconstructed totals using the same rows under fixed and random effects. Three Peto odds ratios were left out because Peto pooling is a fixed-effect procedure. The original model reproduced the published interval in all 49. Cochran’s Q and I² also matched within the printed precision. Q sums squared deviations from the fixed estimate weighted by inverse variance, using log ratios for RR. I² is 100 times the larger of zero and (Q − degrees of freedom) / Q, with zero used when Q is zero. For RR the alternative also changes the weighting method from Mantel–Haenszel to inverse variance.

In six comparisons the fixed interval excluded no effect and the random interval included it. All six combined two rows. The random model allows effects to vary across studies, but two rows give little information about that variation. Neither model answers which treatment is best. A change in interval coverage alone cannot establish that the published analysis was inappropriate.

| NICE figure | Outcome versus placebo | NICE model | Fixed estimate [95% CI] | Random estimate [95% CI] |
|---|---|---|---|---|
| 137 | Bupropion, parent-rated symptoms, SMD | Fixed | −0.63 [−1.01, −0.25] | −0.87 [−1.85, 0.12] |
| 153 | Modafinil, teacher-rated symptoms, MD | Random | −8.98 [−11.90, −6.06] | −8.17 [−22.74, 6.40] |
| 181 | Immediate-release methylphenidate, clinical improvement, RR | Fixed | 6.42 [2.31, 17.85] | 5.22 [0.38, 71.41] |
| 187 | Methylphenidate, self-rated symptoms, SMD | Random | −0.97 [−1.57, −0.36] | −0.94 [−2.06, 0.19] |
| 196 | Methylphenidate, investigator-rated hyperactivity, SMD | Random | −0.52 [−0.89, −0.14] | −0.41 [−1.06, 0.25] |
| 217 | Atomoxetine, investigator-rated symptoms, SMD | Random | −1.03 [−1.22, −0.84] | −0.82 [−1.80, 0.16] |

Five overlap the single-row omission results. Figure 137 adds a distinct case. Both rows favored bupropion, but the estimated effects differed substantially (−1.45 and −0.43). This makes the random-effects interval wider even though its point estimate is further from zero.

## Audit coverage and limits

[Coverage by decade](historical_summary.txt) and the [per-paper ledger](older_coverage.csv) distinguish source access from numerical checks. Europe PMC returned records for all 10,555 indexed PMIDs in 133 batches. We screened 1,221 full texts and 9,034 abstracts. Another 289 records provided metadata only. We excluded seven correction notices, three retracted or withdrawn publications and one retracted and replaced article. Of the 552 pre-2000 records, 504 abstracts yielded only one matching calculation.

The archive returned service errors before all 3,371 records with PMC identifiers could be checked for text. Full text means version-one PMC XML with matching PMID and body paragraphs. Otherwise we used the indexed abstract where available. SHA-256 covers the XML bytes or the UTF-8 abstractText field before cleanup. Access failures and formatting differences make comparisons of flag rates across decades unreliable.

The [check ledger](older_checks.csv) contains 10,397 automated checks in 894 papers. Of these, 500 checks across 173 papers need context. A further 27 matched a possible one-tailed interpretation. A flag can reflect extraction, notation, adjusted probabilities, or rounding. [Selected notes](context.json) cover particular passages only. This is not a systematic evaluation of data quality, bias or treatment efficacy.

### Retractions and citation timing

The [notice ledger](linked.csv) includes 182 relationships across 176 records. For 99 links the metadata supplied no linked PMID. See the bibliographic reference where available. A missing notice cannot establish that a paper has never been corrected.

[Tracing citations](citation_timing.csv) found eight citing-paper and source pairs involving three retracted or withdrawn records. Five predate their notices. Three postdate the notices and involve two citing articles. Dates use the earliest listed journal publication or collection date in PMC and the first publication date of the notice in Europe PMC. They cannot establish when authors selected references. The keyword screen looks for retraction, withdrawal, replacement or republication stems in the reference and linked paragraphs. It can miss indirect references.

- A [June 2023 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498659/) cites Jang et al. in background discussion and Turygin et al. in limitations. The [January](https://pubmed.ncbi.nlm.nih.gov/36621407/) and [February](https://pubmed.ncbi.nlm.nih.gov/36746680/) notices preceded publication. These passages do not establish that the papers supplied pooled data.
- A [2021 neuroimaging article](https://pmc.ncbi.nlm.nih.gov/articles/PMC8635373/) cites Cai et al. alongside other network research after a [withdrawal notice](https://pubmed.ncbi.nlm.nih.gov/27876156/). The original DOI matches the cited reference.
- Twelve further citations concern a [retraction with replacement](https://pubmed.ncbi.nlm.nih.gov/29516086/). We kept these separate because the identifier does not distinguish which version the citing authors read.

### Sensitivity to printed precision

Of 470 flagged p-value checks, [54 across 33 papers](thresholds.csv) fell on opposite sides of 0.05 under conventional unadjusted tests after allowing half a printed unit for the statistic and for p-values reported as equalities. We held degrees of freedom fixed, used two-sided t, z and correlation tests and upper-tail F and chi-square tests, and skipped ambiguous inequalities and scientific notation. This subset excludes possible one-tail matches. There were 31 printed below and 23 printed above. These counts describe the parser output. In particular, r(2) can represent a squared correlation rather than two degrees of freedom.

[One stimulation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4531340/) gives F(1,13) values of 2.32 and 2.18. Ordinary F tails give 0.152 and 0.164, while two-sided t tests with 13 degrees of freedom give 0.037 and 0.048, matching both printed probabilities. The methods mention paired t-tests. A statistic label may explain the discrepancy. In [another study](https://pubmed.ncbi.nlm.nih.gov/26379533/), the authors explicitly report corrected probabilities with uncorrected degrees of freedom, making ordinary recalculation insufficient.

## Reference comparisons

We traced all 37,973 distinct citing-paper and PMID pairs back to the XML. Of 10,555 records, 6,518 had multiple citing papers. For each citation, we compared its title and year with the most frequent indexed variant. We flagged an absolute difference over one year or a Jaccard similarity below 0.5 between sets of case-folded title words. These screening thresholds produced [250 citation differences](reference_flags.csv) across 175 PMIDs. Variations in translation, abbreviated titles, and online versus print dates are possible. Agreement between citations cannot verify the original publication.

## Reproduction

From this directory, run the following against the saved CSVs with Python 3.12 and SciPy.

```sh
python thresholds.py
python historical_summary.py
python -m unittest test_history
python explorer.py
```

To reconstruct the index, run `python history.py` with the original 2020–2025 XML cache, then `python references.py`. Run `python fetch.py` from ../reviews for the review metadata cache. From this directory use `python expand.py` for online retrieval and `python older_audit.py` to rebuild from cached inputs. Use `python linked.py` for notice metadata and `python citation_timing.py` to trace citations. Review context notes again if the sources change. Run `pdftotext -layout nice.pdf nice.txt` on the linked NICE review and pass the result to `python forest.py nice.txt`, then run `python binary.py nice.txt` and `python models.py nice.txt`. The [medication report](../medication/README.md) supplies the PDF digest. Source availability and notices can change.
