# Which widely cited ADHD claims need context?

The [ranking](impact.csv) orders all 10,555 historical records by Europe PMC citedByCount from the December 2026 metadata snapshot, breaking ties by PMID as a string. This is a ranking within our selective 1971–2019 index. It excludes newer papers and studies missing from the extracted reference lists. Europe PMC counts differ from Google Scholar and can change. They include citations outside our study sample. The separate sample_citers column counts citing papers among 1,926 sampled articles. Neither measure establishes validity.

## What was checked

The top 100 ranged from 463 to 3,811 citations. We screened 20 full texts and 79 abstracts, with one metadata-only record. Seven had indexed notices. Only ten yielded matching numerical statements. Of 507 checks, 409 came from [one U.S. survey](https://pubmed.ncbi.nlm.nih.gov/29363986/). Results cannot estimate an error rate for highly cited research.

All 13 automated flags came from [one brain-volume paper](https://pubmed.ncbi.nlm.nih.gov/28219628/) at rank 47. The archived tables include possible missing decimal points and reversed interval endpoints. A [published correction](https://pubmed.ncbi.nlm.nih.gov/28506628/) is linked. Whether it covers those specific entries remains unresolved. No flagged p-value in this subset met our rounding-aware threshold rule.

[Individual evidence notes](impact_notes.json) cover the top 50. The first 21 comprise one full text, 19 abstracts and one availability note. Ranks 22–50 add nine full-text screens and 20 abstract reviews. Abstract reviews cannot resolve details omitted from the abstract. Indexed corrections whose contents could not be verified remain open.

## Checking two US survey estimates

When the same children and weights contribute to both estimates, the proportion ever diagnosed times the proportion still current among them equals the overall current proportion. We checked the Results sections manually, separately from the automated flags above.

* [2011 survey, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4473855/#T1) reports 11.0% ever diagnosed and 8.8% current. The Results give 82.3% current among those ever diagnosed. Multiplication gives 9.053%. Even the lower bounds for rounding to one decimal place give 10.95 × 82.25 / 100 = 9.006375%, above the upper rounding bound of 8.85%. But the table includes 76,015 respondents for ever diagnosed and 75,840 for current ADHD. The difference of 175 respondents is unweighted. Resolving this would require weighted totals by response status and the denominator used for 82.3%. The published figures alone do not establish an error.
* [2016 survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC5834391/) gives 9.4 × 89.4 / 100 = 8.4036%, consistent with 8.4%. This checks internal arithmetic only. The survey redesign and different age ranges preclude reading the difference between the two headline figures as a trend.

## Following influential claims into later papers

The [citation trace](impact_trace.csv) records 401 source and citing-paper pairs for three deliberately selected claims. Using structured reference IDs in archived PMC XML, we located linked body paragraphs and searched 165 characters before each citation for the source-specific number patterns in [impact.py](impact.py). Multiple references, unrelated numbers, missing cross-links and alternate phrasing limit this search. These are candidates, not counts of inaccurate citations.

| Original claim | Sample citers | With linked paragraphs | With number nearby |
|---|---:|---:|---:|
| [Persistence at 25](https://pubmed.ncbi.nlm.nih.gov/16420712/), 15% or 65% | 113 | 110 | 34 |
| [Peak cortical thickness](https://pubmed.ncbi.nlm.nih.gov/18024590/), three years | 63 | 58 | 3 |
| [Prevalence in youth](https://pubmed.ncbi.nlm.nih.gov/17541055/), 5.29% | 225 | 215 | 25 |

The [2006 persistence meta-analysis](https://pubmed.ncbi.nlm.nih.gov/16420712/) reports about 15% meeting full criteria at 25 and about 65% when partial remission is included. The second estimate includes the first group. A [2023 introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC9849696/) describes 65% as continuing to meet diagnostic criteria without specifying partial remission. A [different paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612406/) distinguishes persisting difficulties from full criteria. A [2024 introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099612/) cites the review alongside another reference for 15% complete remission. The 2006 estimate of 15% concerns persistent full diagnosis. This observation does not assess the other reference or invalidate the citing papers’ primary analyses. The frozen modern notice ledger lists no notices for these three citing records.

The [2007 imaging study](https://pubmed.ncbi.nlm.nih.gov/18024590/) compared 824 scans of 446 children. The difference of 10.5 minus 7.5 years describes the median age at which cortical points reached peak thickness. [One later account](https://pmc.ncbi.nlm.nih.gov/articles/PMC10525904/) retains this endpoint. The result cannot establish an individual child's overall developmental age.

The [5.29% estimate](https://pubmed.ncbi.nlm.nih.gov/17541055/) refers to children and adolescents. The [later 7.2% estimate](https://pubmed.ncbi.nlm.nih.gov/25733754/) comes from a different synthesis. A [time-trend analysis](https://pubmed.ncbi.nlm.nih.gov/24464188/) found no independent association with study year after adjustment. Subtracting these prevalence estimates cannot establish a rise in underlying prevalence.

## Reproduction

Run `python impact.py` from this directory with the cached historical MED metadata and modern sample XML described in [HISTORY.md](HISTORY.md). Then run `python -m unittest discover` and `python explorer.py`. The ranking and citation trace are generated. The interpretive notes are manually written.
