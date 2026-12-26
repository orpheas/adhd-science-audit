# Do the published inputs support the reported peak statistics?

**A potentially material question concerns what the numbers measure.** In [Liloia et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9599506/), all six signed magnitudes for Lim closely match conversions of probabilities reported for whole clusters. Thirteen values from two other experiments match conversions of a reporting threshold. Neither a cluster probability nor a threshold identifies the observed statistic at a peak. The numerical pattern warrants checking the input derivation before interpreting effect sizes.

The authors explain that PSI-SDM uses effect information and that they converted Z or p values when t statistics were missing. We checked the public archive. We cannot establish which conversion steps the analysts took, which files ran, or whether the conclusions would change. This is a targeted check of 19 entries, not a validation of every effect estimate.

## Source comparisons

| Source | Primary report | Downloaded absolute t values | Independent conversion |
|---|---|---|---|
| [Lim, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3656087/#pone-0063660-t003) | Cluster p values <.0001, .007, .003, .034, .014, .001 | 3.98, 2.54, 2.86, 1.86, 2.25, 3.24 | All six within .006 using 56 df |
| [Roman-Urrestarazu](https://pmc.ncbi.nlm.nih.gov/articles/PMC4854937/#Fig1) | Two regions reported at whole-brain corrected p < .05 | Both 1.66 | .05 gives 1.664 using 81 df |
| [Tamboer, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4565889/#Tab2) | Eleven uncorrected trends at p < .05, more than 200 voxels | All eleven 1.66 | .05 gives 1.662 using 92 df |

For each source we used the upper-tail Student t quantile with group sizes summed minus two, treating inequalities at their boundary. This is an illustrative calculation with assumed degrees of freedom. Covariates, spatial correction and permutation testing can change the reference distribution. For example, p < .05 gives a bound even for an ordinary t test. It cannot tell us whether two different peaks had the same strength. A cluster test also depends on the extent of the region.

Two rows in supplementary Table S1 need context. Lim’s row lists six reductions and family-wise error correction, but the primary table marks only two as surviving that correction. Tamboer’s row lists random-field correction. The primary study attempted this and found no significant group differences. Its 11 input locations came from the alternative uncorrected analysis. These descriptions could be mistaken for the evidence level of every included location.

## Counts across the article, Table S1 and archive

| Group | Article | Table S1 | Download |
|---|---:|---:|---:|
| ADHD | 149 | 152 (130 reductions, 22 increases) | 152 |
| Dyslexia | 97 | 98 (81 reductions, 17 increases) | 97 |

We checked both directions for all 42 Table S1 experiments. The 24 ADHD rows agree with the files. The article’s 149 equals the earlier review’s count. The later files include [three additional coordinates](CROSS_INPUTS.md). Among 18 dyslexia rows only Eckert 2005 differs. Table S1 gives five reductions and one increase. The file contains five reductions only. The separate no-peak file for Eckert 2016 is outside this comparison.

## Reproduce

Download the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9599506.1/brainsci-12-01367-s001.zip) and [Lim XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3656087/fullTextXML). Run `python sdm_inputs.py archive.zip lim.xml`. Table S1 counts were transcribed from pages 3–5 of Supplementary_Materials_Revised.pdf. The code counts signed values in nonempty input files and reads the Lim table by coordinate. The two .05 bounds were transcribed from the cited papers.

[All 42 rows](sdm_counts.csv) · [19 conversions](sdm_values.csv) · [Code](sdm_inputs.py) · [Coordinate and threshold sensitivity](SPACE_CHECK.md)
