# What did later reviews reuse?

**Two published sets of analysis inputs contain the same two disputed structural MRI coordinates.** This does not imply the later authors introduced the discrepancy. We screened a Europe PMC citation list for [Roman-Urrestarazu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4854937/) and checked the following five reviews. This is a targeted sample.

- [McGrath and Stoodley](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/), file 7, includes both triples. [Our omission check](ROMAN_ATLAS.md) found a change near the reported cingulate peak.
- [Liloia et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9599506/) include both triples in `ADHD_data/Roman.fsl_mni.txt`. Their dyslexia input also contains all eight reduced gray matter coordinates from [Tamboer’s uncorrected trends](CAUDATE_FOCUS.md). They found no significant dyslexia effect, precluding their planned comparison. We did not refit their model.
- [Lukito](https://pmc.ncbi.nlm.nih.gov/articles/PMC7212063/), [Gao](https://pmc.ncbi.nlm.nih.gov/articles/PMC8281314/#T1) and [Yu](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853532/#T1) list the structural sample. Listing a study does not establish which coordinates entered the software.

## Sample discrepancies across reviews

The [primary structural table](https://pmc.ncbi.nlm.nih.gov/articles/PMC4854937/#Tab1) gives 37 of 49 ADHD participants and 17 of 34 controls as male (76% and 50%). Lukito and Liloia agree. Gao and Yu both give **65% and 57%**. The second percentage is impossible with 34 people under standard rounding. The first is possible but conflicts with the original count. The direction of the difference between groups is unchanged, but its size falls from about 26 to 8 percentage points.

We screened every ADHD structural and functional row in Table 1 of Gao and Yu. We tested whether any integer count from zero through the stated group size could produce each printed percentage to the nearest whole percent, accepting ties either way. Of 244 group entries, 22 marked x were unscored. Four of 222 numeric entries failed (1/101 Gao, 3/121 Yu). These are table entries, with repeated cohorts.

| Failed entries | Source check |
|---|---|
| Roman-Urrestarazu controls, both reviews, 34 (57%) | Original 17/34 = 50%. |
| Stevens controls, Yu, 24 (70%) | [Original Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3493096/#t1-pg389) gives 16/24 = 67%. The ADHD group also differs, 19/24 = 79% versus 67% in Yu. |
| Tamm and Juranek ADHD, Yu, 12 (54%) | [Original Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3383331/) already reports 54%. Six of 12 is 50% and seven is 58% rounded. |

Tamm’s Table 1 also reports ADHD subtype percentages of 23%, 69% and 8%. Counts of 3, 9 and 1 out of 13 fit those percentages, and 7/13 fits 54%. The table reports t tests with 21 degrees of freedom, consistent with 13 plus 10 under an ordinary pooled two-group test. The abstract and table specify 12 plus 10. A different denominator is a possibility, not a verified correction.

These checks concern descriptive data. An arithmetic pass cannot verify the source values. We could not determine how these values affected any moderator analyses or overall imaging results.

## Reproduce

Download Europe PMC full-text XML for [Gao](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8281314/fullTextXML) and [Yu](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9853532/fullTextXML) as `PMC8281314.romxml` and `PMC9853532.romxml`, and the [Liloia supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9599506.1/brainsci-12-01367-s001.zip) as `dysrom.zip`. Run `python roman_reviews.py /path/to/folder`. [Table ledger](roman_reviews.csv) · [Code](roman_reviews.py) · [Figure check](ROMAN_FIGURE.md)
