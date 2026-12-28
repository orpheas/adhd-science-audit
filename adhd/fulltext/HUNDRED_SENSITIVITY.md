# Additional checks on the historical top 100

[Paper-by-paper coverage](hundred_screen.csv) · [Original reviews](TOP_100.md) · [Methods inspiration](NOFAKE_PILOT.md)

**One new direction conflict affects how a symptom result can be cited.** The published group difference in rank 48 survives. We found no convincing example of an improperly duplicated scan in the available figures. We could not verify the five linked genetics workbooks.

## Rank 48 · Which way does the association run?

[Castellanos et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2745053/) report pooled correlations of −.61 to −.54 between connectivity estimates and symptom measures. [Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/82d1/2745053/2b1bc7f07675/nihms111213f4.jpg) shows higher (less negative) signed estimates for ADHD, consistent with the text. Table 1 also shows higher inattention scores for ADHD. Group differences alone do not generally determine a pooled correlation's sign. Here the reported spreads constrain it.

Assume Table 1's inattention scores are one of the variables correlated with the signed Figure 4 estimates. Assume ordinary sample SDs, nearest rounding and only the stated two missing ADHD ratings.

* Connectivity means (SDs) are −.01 (.15) for 20 ADHD and −.23 (.12) for 20 controls. The smallest rounded gap is .21. Removing any two ADHD participants can lower the remaining mean by at most .155 × √(19 × 2 / (18 × 20)) ≈ .0504. This follows because the sum of squares between retained and omitted subsets cannot exceed the full sum of squares.
* Inattention means (SDs) are 7.4 (1.6) and 1.2 (.4). The smallest gap after rounding is 6.10. The between-group component of the centered cross-product is therefore at least (18 × 20 / 38) × .15964 × 6.10 ≈ 9.23.
* Even perfectly adverse within-group relationships can subtract at most 19 × .125 × .45 + √(19 × 17) × .155 × 1.65 ≈ 5.67 by Cauchy–Schwarz. This allows the retained participants the entire ADHD connectivity sum of squares.

The pooled sign must be positive under these assumptions. The table footnote mixes current ADHD and lifetime control ratings, while Results mention childhood and adulthood separately. Different score windows, reversed connectivity coding or a reporting error could explain the discrepancy. Verify the matched variables before citing a direction. The authors explicitly found no significant within-group inattention relationship. Their separate group contrast (t = 5.10, df = 38) remains strongly significant.

## Rank 78 · Does one child change the behavioral conclusion?

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC24401/) supplies [commission error percentages](vaidya_errors.txt) in stimulus off/on and response off/on order for ten ADHD and six control participants. We followed the primary analysis in excluding three siblings. Using the printed percentages, we compared off-minus-on changes by a two-sided equal-variance t test, equivalent to the two-group interaction with two sessions. We also tested improvement within ADHD with a one-sided paired test.

| Task | Interaction p | Range omitting one of 16 | Within ADHD p | Range omitting one of 10 |
|---|---:|---:|---:|---:|
| Stimulus | .859 | .555–.988 | .061 | .028–.123 |
| Response | .265 | .164–.421 | .054 | .034–.109 |

The response result passes .05 for two of ten ADHD omissions. These are sensitivity checks only. Rounding can account for the paper's printed .05. No single omission makes either between-group interaction significant. The separate striatal interaction remains consistent with p = .008.

## Rank 7 · Check the identifier before reusing a result

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6481311/#T1) and the replication meta-analysis name rs11420276 for the first locus. The annotation paragraph calls rs112984125 the index variant. [Ensembl](https://rest.ensembl.org/variation/human/rs11420276?content-type=application/json) places the first at GRCh38 chr1:43718522–43718530 and [the other](https://rest.ensembl.org/variation/human/rs112984125?content-type=application/json) at chr1:43707752. These may tag the same signal. Verify the intended marker before assigning the table odds ratio to the narrative variant. The 12-locus threshold count stands.

## Rank 90 · Pooled PET associations

[Recalculation](NOFAKE_PILOT.md) shows that all five pass the authors' threshold. Counting both tracers together would remove the hypothalamus finding and leave the caudate uncertain at published precision. This is an alternative analysis.

## Figure review and detection limits

[66 JPEGs from 19 papers](hundred_images.csv) were compared within and across figures with the existing [SIFT matching procedure](imaging_scan.py). Run `python hundred_images.py /tmp/figure-cache` with OpenCV 4.11.0.86. [Output](hundred_image_results.txt) uses zero-based manifest indices. Of 22 directional matches, 18 were unique unordered pairs including self-matches. All were within papers.

| Manifest indices | Visual review |
|---|---|
| 3, 4–6 | Repeated cortical surfaces across ages and maps in rank 13 |
| 23, 34, 64 | Shared anatomical backgrounds in ranks 35, 48 and 90. The colored overlays differ. |
| 8, 16, 25, 29–30, 48, 50–53, 55, 58–60 | Repeated chart axes, lettering, panel layout or task schematics |

Each image was separately paired with its central 80% crop by width and height, the mirrored crop and the crop scaled to 75%. Matching recovered 66/66, 66/66 and 60/66 respectively. These favorable pairwise tests do not measure sensitivity to small edits, establish specificity or authenticate original scans.

## Coverage limits and reproduction

This automated pass covered the first 31 verified full texts. [Ranks 53 and 71](FAMILY_SCREENING.md) received separate manual table checks. We looked for adjacent t or F statistics with explicit degrees of freedom and decimal p-values. All [16 occurrences](hundred_tests.csv) in three papers allow the printed p after rounding, using one-sided planned t tests for rank 78. Some occurrences repeat. Run `python hundred_sensitivity.py` for the bounds, tests and omission checks. Zero matches indicate no eligible extraction. This pass cannot assess all analyses in those papers.

The PMC HTML search for links ending in xls, xlsx, csv, tsv or zip located five workbook links for rank 7. PMC returned a download challenge, Europe PMC declined supplementary access and the publisher mirrors did not return usable spreadsheets. We could not test formulas, shifted rows or transformed columns. The search excludes external repositories and unexamined supplements. No raw image or genetic data were reprocessed.
