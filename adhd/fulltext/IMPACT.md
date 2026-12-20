# Which widely cited ADHD claims need context?

The [ranking](impact.csv) orders all 10,555 historical records by Europe PMC citedByCount from the December 2026 metadata snapshot, breaking ties by PMID as a string. This is a ranking within our selective 1971–2019 index. It excludes newer papers and studies missing from the extracted reference lists. Europe PMC counts differ from Google Scholar and can change. They include citations outside our study sample. The separate sample_citers column counts citing papers among 1,926 sampled articles. Neither measure establishes validity.

## What was checked

The top 100 ranged from 463 to 3,811 citations. We screened 20 full texts and 79 abstracts, with one metadata-only record. Seven had indexed notices. Only ten yielded matching numerical statements. Of 507 checks, 409 came from [one U.S. survey](https://pubmed.ncbi.nlm.nih.gov/29363986/). Results cannot estimate an error rate for highly cited research.

All 13 automated flags came from [one brain-volume paper](https://pubmed.ncbi.nlm.nih.gov/28219628/) at rank 47. The archived tables include possible missing decimal points and reversed interval endpoints. A [published correction](https://pubmed.ncbi.nlm.nih.gov/28506628/) is linked. Whether it covers those specific entries remains unresolved. No flagged p-value in this subset met our rounding-aware threshold rule.

[Individual evidence notes](impact_notes.json) cover every record with at least 1,000 citations, including one availability note. Of these 21, only one had its full text screened. The rest were 19 abstracts and one metadata record.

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
