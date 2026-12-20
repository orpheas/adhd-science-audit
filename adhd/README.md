# ADHD trial reporting pilot

**Two results need source-data follow-up.** One concerns a time effect in a training study. The other concerns whether experimenters could guess treatment assignment. Neither comparison establishes whether a treatment works.

The [70 records](pilot.json) came from Europe PMC on 2026-12-20 using `TITLE:ADHD AND OPEN_ACCESS:y AND PUB_TYPE:"Randomized Controlled Trial" AND FIRST_PDATE:[2020-01-01 TO 2025-12-31]`. This convenience sample includes studies about ADHD. It misses papers using only the expanded diagnosis in the title. Indexing alone does not establish trial eligibility or independence.

All 70 version-one PMC XML files loaded. The upstream [statcheck verifier](../python/tools/verifiers/statcheck.py) recognized **218 inline test reports in 25 papers**. The other 45 had no matching text. Of 218 reports, 28 across 11 papers exceeded the verifier's tolerance. Four landed on opposite sides of p = .05. Only these four received contextual review. The [ledger](checks.json) records every match, paragraph number, source URL and XML digest.

## Four threshold crossings

| Report and location | Printed | Recalculated | Interpretation |
|---|---|---|---|
| [Attention training vs mindfulness](https://pmc.ncbi.nlm.nih.gov/articles/PMC10173353/), mindfulness vs passive control, main effect of time | F(1,30) = 0.88, p = .035 | .355693 | The printed F implies partial η² = 0.88/(0.88+30) ≈ .029. The printed η² of .14 implies F ≈ 4.88, compatible with p ≈ .035. Check the original ANOVA output. The separate group-by-time interaction has its own test. |
| [Adolescent stimulation trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9899574/), experimenter guesses | χ²(1) = 3.9, p = .28 | .048286 | Check the guess counts, test specification and analysis output before drawing conclusions about blinding. This comparison concerns experimenters only. |
| [TikTok content study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12647241/), non-evidence-based treatment intentions | F(2,487) = 3.098, p = .079 | .046030 | Table 4 shows one predictor at step 1 with t = 1.760. Squaring gives 3.098 after rounding. F(1,487) gives p = .079016. A numerator degrees-of-freedom typo plausibly explains this. |
| [Random noise stimulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC10394047/), Fz activity | t(20) = −1.99, p = .03 | .060437 two-sided | Explained. The paragraph explicitly gives both tails. The directional p is .030219. The [correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10468507/) concerns author names. |

Europe PMC linked notices were checked through the core metadata in the manifest. Later versions or unindexed notices may exist. Verify the current publisher record before citing a discrepancy.

## Reproduce from the repository root

Use Python 3.12 and SciPy 1.17.0 as in the pilot. No production database or cloud credentials are needed.

```sh
python -m pip install scipy==1.17.0
python -m unittest discover -s adhd
python adhd/screen.py > rerun.json
diff -u adhd/checks.json rerun.json
python adhd/screen.py PMC10173353 PMC9899574 > selected.json
```

The default run downloads PMC version 1 into ignored adhd/cache and reuses it. For fresh downloads use a new directory with --cache. Custom IDs skip metadata lookup, so check corrections separately. Failed records have an error field and cause a nonzero exit.

The verifier uses upper-tail F and chi-square probabilities and two-sided t, r and z probabilities. It uses a minimum .002 tolerance and considers reported p precision, but rounded statistics, adjusted tests, repeated mentions and XML formatting can affect results. The review count includes directional matches. Body paragraphs exclude tables, figure blocks and supplementary material. This screen cannot assess bias, selective outcomes, underlying data accuracy, clinical importance or misconduct.
