# ADHD full-text audit | 2020–2025

[ADHD and neuroinflammation | 22 full texts and a reanalysis of blood TNF-α](NEUROINFLAMMATION.md)

[Browse the historical extension, 1971–2019](HISTORY.md)

[Open the searchable report](explorer.html) · [Coverage by paper](coverage.csv) · [Summary counts](summary.txt) · [Linked notices](notices.csv)

**1,926 papers were analyzed.** We checked 12,511 reported numbers across 651 papers. The other 1,275 analyzed papers had no numerical match for these specific tests. The screen identified 532 entries in 189 papers for review. These are candidates, not an estimate of research errors. Repeated mentions of the same result can contribute multiple entries.

## Examples checked against the articles

| Paper | Source comparison | Interpretation |
|---|---|---|
| [Methylphenidate and burn injury](https://pmc.ncbi.nlm.nih.gov/articles/PMC7372158/#tab04) | For 60–90 days the text reports a hazard ratio of 0.51 and a 95% interval of 0.42–0.41. Table 4 gives **0.42–0.61**. | The table resolves the reversed bounds and preserves the direction of the association. This was an observational comparison. |
| [Early childhood particulate exposure](https://pmc.ncbi.nlm.nih.gov/articles/PMC9740780/#ijerph-19-16138-t003) | For the highest PM2.5 quartile the prose gives an adjusted hazard ratio of 1.79 with limits 1.13–1.37. Table 3 gives **1.58–2.02** for that estimate. | Both intervals are above 1. The table contains the point estimate. The prose does not. |
| [Maternal pre-pregnancy weight](https://pmc.ncbi.nlm.nih.gov/articles/PMC7394963/) | The unadjusted class II obesity row and prose both show 2.24 with limits 2.12–1.38. The sibling comparison in that row is 1.06 (0.82–1.36). | The unadjusted upper bound remains unresolved. The sibling comparison addresses a different question and its interval includes 1. |
| [Emotional fluctuations in adults](https://pmc.ncbi.nlm.nih.gov/articles/PMC7769943/#T5) | Table 2C, GenderM, prints B = 0.646 and OR = 2.928. Exponentiating gives **1.908**. For Anx/depr, B = −0.654 gives 0.520 while the table gives 1.923, close to the reciprocal. | Eighteen of the 22 coefficient flags came from this one paper. Verify the reference categories, scaling and original model output before interpreting individual rows. |
| [Diet review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9608000/) and [gut–brain review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754923/) | Both repeat 0.65 with limits printed as “044” and 0.97, also present in the [earlier abstract](https://pubmed.ncbi.nlm.nih.gov/30986731/). | The same malformed number recurs. Counting papers overstates the number of distinct underlying problems. |

No linked correction was found for these examples in the Europe PMC snapshot. The comparisons establish what the deposited versions say. They do not establish which model produced the intended result, misconduct, or a treatment recommendation.

## What was checked

| Check | Matches | Papers with matches | Entries for review |
|---|---:|---:|---:|
| [Table interval candidates](checks.csv) | 7,608 | 186 | 62 |
| [Prose confidence intervals](checks.csv) | 1,344 | 227 | 19 |
| [Reported test statistics and p-values](checks.csv) | 3,345 | 344 | 429 |
| [Logistic regression coefficients and odds ratios](odds.csv) | 214 | 15 | 22 |

The XML contained 5,563 table blocks. An interval candidate is a number with two bracketed limits in a table whose header mentions 95% confidence intervals. The actual column may contain another statistic. We tested whether the bounds contain the estimate in printed order. We used the [earlier interval parser](../reviews/screen_reviews.py) in body paragraphs, excluding tables, figure blocks and supplementary sections. The [upstream verifier](../../python/tools/verifiers/statcheck.py) recomputed conventional t, F, correlation, chi-square and z probabilities. Its tolerance reflects p-value precision with a .002 minimum. An additional 34 matches compatible with a one-sided calculation are separated from the review count. Rounding the statistic, adjusted tests and multiple comparisons can explain flags. Table locations count XML blocks, rows and cells from 1, which can differ from printed labels. The odds screen uses explicit coefficient and OR columns and allows rounding of both values. It assumes the same contrast and unit.

### Funding and conflicts

We detected funding markup or a relevant section in 1,212 papers, structured funding-source tags in 873 and conflict markers in 1,310. A marker can include a statement of no funding or no conflicts. A list of 13 company names matched funding text in 52 papers. This is a search aid only. For example, [one record](https://pmc.ncbi.nlm.nih.gov/articles/PMC7754321/) lists Takeda Pharmaceutical Company (Shire) as a source, [another](https://pmc.ncbi.nlm.nih.gov/articles/PMC7753051/) mentions the Takeda Science Foundation, and [a third](https://pmc.ncbi.nlm.nih.gov/articles/PMC7272031/) discusses author symposium support. Missing markup is inconclusive.

### Figures and supplementary files

[Inventory](assets.csv) · [File checks](asset_checks.csv)

- The articles contained 4,411 figure blocks. Blocks can reference multiple files. For every eighth sampled record starting at the first, we selected linked JPEG and PNG files. We decoded 218 of 543 selected images from 76 papers. No two had identical dimensions and RGBA pixels. Crops, panel reuse, rotations and other transformations were outside this initial check. See the [expanded screen](IMAGING.md).
- We selected 106 linked CSV, TSV and XLSX supplements across all included papers and read 43 files from 27 papers. They contained 19,415 nonempty rows and 10,126 formula cells. We found no exact duplicate files. In nine files 68 rows repeated an earlier row of at least three populated fields on the same sheet. Repeated measurements, labels or categories are possible. No participant-level rows are distributed.
- The 1,812 error-typed cells were all stored as **#NULL!** without formulas in two supplements, [inhibitory control training](https://pmc.ncbi.nlm.nih.gov/articles/PMC7703966/) and [appointment cancellation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8604341/). These may represent missing values. We did not execute formulas, infer the authors' missing-data policy or reconstruct study endpoints.
- Only 100 papers contributed readable selected assets, 91 of them from 2020–21. This limited subset cannot support a prevalence estimate for figure reuse or dataset problems.

## Sampling, exclusions and reproducibility

On 2026-12-20 the [Europe PMC search](fetch.py) returned 4,425 MED records marked open access with ADHD or the expanded phrase in the title. There were 4,408 distinct PMC IDs. We sorted each first-publication year by SHA-256 of the PMC identifier and selected the first 380, giving [2,280 records](sample.csv). The unit is a paper, not an independent trial. Reviews, case reports and other article types are included.

We downloaded 1,956 XML files, including 50 through Europe PMC when the version-one PMC archive was unavailable. The [retracted article](https://pubmed.ncbi.nlm.nih.gov/33599776/) and 29 notices were excluded from analysis. Of included papers, 34 had linked errata. Their original statistics remain screening data only. Check the notices before interpreting any match. Linked notice searches can miss subsequent updates.

Archive and fallback connection failures left 324 XML records unavailable. Analyzed counts were 374, 372, 372, 373, 377 and 58 respectively from 2020 through 2025. **Do not interpret the low 2025 count as a publication trend.** The [ledger](coverage.csv) has file hashes, source filenames and exclusion status. Europe PMC filenames indicate a live full text whose version may differ from the archive. Assets were matched by exact filename, subject to size limits and available formats.

### Reproduce offline

Use Python 3.12 with SciPy 1.17.0 and Pillow 13.0.0. Run in this directory.

```sh
python report.py | diff -u summary.txt -
python -m unittest discover
python explorer.py
```

To repeat downloads or fill gaps, use a separate working copy. A refresh can change coverage and snapshot tests. The local cache is excluded from Git. The [image forensics follow-up](IMAGING.md) includes nine CC BY figures for comparison. Full papers and workbook contents remain excluded.

```sh
python fetch.py
python fallback.py
python notices.py
python audit.py
python odds.py
python assets.py
python recover_assets.py
python inspect_assets.py
python report.py > summary.txt
python explorer.py
```

## Reading the explorer findings

Open [potentially material review findings](explorer.html#issues) or use the finding filters within each tab. The counts reflect the current search and other filters. A paper can appear in multiple tabs. NICE counts estimates and individual rows. Do not sum tab counts as unique studies.

Each label summarizes one finding for the displayed record. Open the record to check the scope, sources and other flags. Labels are navigation aids, not a systematic risk-of-bias assessment.

* **Potentially material** identifies retracted or replaced records, selected findings that could change interpretation or reliance on a result, and NICE pooled intervals sensitive to model choice or row omission. A later citation may misstate a sound original result.
* **Needs verification** includes unresolved arithmetic, notices and citation differences. Crossing .05 in a standard recalculation alone is insufficient to establish a material problem.
* **Interpretation note** highlights limits, context or a resolved discrepancy.
* **Checks matched** applies only to the numbers tested and the precision available.
* **Not assessed** includes missing text, notice records and screens without applicable results or individual notes.

[Finding rules and selected judgments](findings.js) prioritize retractions and notice records, then selected PMID-specific findings, then automated flags, notices and available evidence notes. The individual notes are selective. More issues may exist in any category. Rebuild with `python explorer.py` and check mobile interactions with `python check_findings_browser.py` using Playwright and Chromium.
