# Does the scan comparison support a medication effect?

[Source register](extended_evidence.csv) · [Count and threshold calculations](imaging_recheck.py) · [Output](imaging_recheck.txt)

## Rank 246 · Two problems with Figure 5

**The study does not establish that medication normalizes connectivity.** The main comparison of 247 children with ADHD and 304 controls reconciles. In the separate medication analysis, the reported subgroup counts do not reconcile and one plotted comparison conflicts with the Results.

### Who contributed scans?

| Source in the archived Tomasi and Volkow article | ADHD counts |
|---|---|
| [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#T1) | 255 across four sites |
| [Demographic results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#P15) | 115 medication naïve + 67 receiving medication + 73 missing status = 255 |
| [Subject motion](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#P13) | Eight exclusions leave 247 |
| [Figure 5 caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#F5) | 119 unmedicated + 68 medicated = 187 with known status |

If status was unchanged, 174–182 children could have known status after exclusions. The range covers every allocation of the eight exclusions between children with and without recorded status. The caption exceeds even the upper bound by five. If all 187 belong to the final 247, the remaining 60 are fewer than the minimum 65 missing after exclusions.

“Medication naïve” and “unmedicated” can describe different histories. A later update to missing records, different coding or a caption error could explain the counts. Resolving this requires the status definitions and counts before and after motion exclusions, ideally by site. The discrepancy does not demonstrate that records were removed improperly.

### Which comparisons do the stars mark?

We read the brackets in the [original Figure 5 image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f8a6/3479644/e7ab31633c90/nihms408692f5.jpg) against the [medication results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#P25). The legend identifies controls in white, unmedicated ADHD in black and medicated ADHD in gray. A star means p < .05.

| Measure | Controls vs unmedicated | Controls vs medicated |
|---|---|---|
| Short-range orbitofrontal cortex/insula | Star | No star |
| Short-range ventral striatum | Star | No star |
| Long-range cerebellum | **Star** | Star |
| Long-range superior parietal cortex | No star | Star |

The text describes the lower long-range connectivity as absent in unmedicated children. The cerebellum panel marks both comparisons with controls, so the plotted finding extends to unmedicated children there. Neither long-range panel marks a direct medicated-versus-unmedicated contrast. Lack of a bracket cannot establish equality.

For the short-range measures the authors explicitly report p > .1 for the direct medication-group comparison. A significant comparison with controls in one subgroup and a nonsignificant comparison in another do not demonstrate that those subgroups differ. Treatment was observational, and scan-day medication exposure was undocumented. Obtain the actual subgroup contrasts and their uncertainty before interpreting a medication effect.

The figure’s SHA-256 is `9b79a5eb3f3e5f514475b7f4f717131ed778b708863607c117028f51236c4e0d`. Europe PMC and Crossref supplied no linked correction resolving the discrepancy. We checked the public manuscript and Figure 5. We could not retrieve the supplement or verify individual medication records.

## Rank 160 · The network result also depends on the number of tests

[Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6870909/) report a tendency toward a more regular network in boys with ADHD. Their strongest local efficiency contrast was at density .15, selected after comparing densities across .05–.50. [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6870909/#fig1) shows many more than four tested densities. The authors disclose the absence of adjustment.

**Even a family of four tests would put the smallest local efficiency p above .05** under Bonferroni correction (.016 × 4 = .064). This sensitivity check uses a lower bound on the number of tests. It does not estimate an exact adjusted p for this correlated series. A permutation test of the maximum across the actual density grid could give a less conservative result.

[Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6870909/#fig3) shows global efficiency p=.144 with all retained subjects. Its caption gives p=.039 after removing one control outlier. The plotted primary result retains that observation. The exclusion sensitivity does not establish an overall global difference.

### Can we reproduce the regional statistics from the graph?

The [Figure 4 source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78b7/6870909/40c5c9547a98/HBM-30-638-g004.jpg) labels the bars as means and standard errors. We recorded the upper and lower caps in the 307 × 262 JPEG. For each group the cap midpoint estimates the mean and half the height estimates its standard error. The common vertical scale cancels in a t statistic. We used 19 boys with ADHD and 20 controls and assumed equal variances.

All 11 directions match Table II. Ten reconstructed values differ by less than 0.1 from the printed t statistics. For the left middle temporal pole the plot gives about 2.55 versus 2.22. The printed value falls outside conservative one-pixel bounds and inside the wider two-pixel outer bounds. Those bounds allow midpoint and half-height errors to vary independently, so inclusion does not prove a simultaneous fit. Both estimates remain nominally significant and neither passes correction for 90 regions.

[Coordinates and reconstruction](wang_figure.py) · [All 11 comparisons](wang_figure.csv). Source SHA-256 `2b5957e85052d42c48aae715ca1ee06d8320af1ab84dc923313ce4f4c8bfae78`. To resolve the small graphical discrepancy we would need numerical group means and standard errors or a higher-resolution plot. Neither this check nor the threshold analysis tests for alteration of raw scans.
