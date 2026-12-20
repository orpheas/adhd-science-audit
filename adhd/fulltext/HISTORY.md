# ADHD research before 2020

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

## Audit coverage and limits

[Coverage by decade](historical_summary.txt) separates the index from the subset with source text. For [1,552 targeted lookups](older_coverage.csv), we selected all 552 pre-2000 records and the 500 most cited in each of the 2000s and 2010s, breaking ties by PMID as a string. We retrieved linked notices from Europe PMC and excluded records with retraction, concern or erratum-for links, including [this 2014 paper](https://pubmed.ncbi.nlm.nih.gov/25006969/) with a [retraction and republication notice](https://pubmed.ncbi.nlm.nih.gov/29516086/). Erratum links remain visible. Untargeted citations may have unchecked notices.

We used PubMed Central version-one XML if available with a matching PMID and body paragraphs. Archive errors limited the available full texts. Otherwise we used the indexed abstract where available. We also retained abstract screens from the previous 2015–2019 review index for additional records outside the targeted sample. The explorer prioritizes the new screen over overlapping earlier checks. The [historical check ledger](older_checks.csv) covers the targeted sample. The remaining abstract matches come from the [review ledger](../reviews/intervals.csv).

The same [numerical rules](README.md) apply for paragraph p-values and intervals and table interval candidates. This extension did not screen historical figure images, workbook files or coefficient columns. Amber rows are leads. Adjusted tests, transcription, rounding and extraction issues all require checking against the original. Coverage differences across decades reflect selection, archiving, and formatting. Avoid interpreting them as changes in the reliability or prevalence of ADHD.

## Reproduction

From this directory, run the following against the saved CSVs with Python 3.12 and SciPy.

```sh
python historical_summary.py
python -m unittest test_history
python explorer.py
```

To reconstruct the index, run `python history.py` with the original 2020–2025 XML cache, then `python older_audit.py` with network access. Run `pdftotext -layout nice.pdf nice.txt` on the linked NICE review and pass the result to `python forest.py nice.txt`. The [medication report](../medication/README.md) supplies the PDF digest. Source availability and notices can change.
