# PET and SPECT checks in ADHD

**One PET study’s two highlighted genetic associations need verification.** The genotype counts point in the opposite direction from the discussion, and the reported test statistics change which interactions pass the authors’ threshold. In a separate SPECT study, four plotted correlations closely match the text.

## Kautzky et al. (2020) · PET and serotonin-related variants

The [discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC7138849/) emphasizes rs1328684 and rs130058. Two checks affect how those results can be interpreted.

### Which group carried more copies?

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7138849/#Tab1) specifies the order of the three counts as major-allele homozygotes, heterozygotes and minor-allele homozygotes. The methods describe coding from zero to two. The mean number of minor alleles per person is therefore (second count + twice the third count) divided by the group size.

| Variant | ADHD counts | Control counts | Calculated means, ADHD vs controls | Discussion, ADHD vs controls |
|---|---|---|---|---|
| HTR2A rs1328684 | 12/4/0 | 4/16/2 | 0.250 vs 0.909 | 1.69 vs 1.22 |
| HTR1B rs130058 | 5/11/0 | 16/4/2 | 0.688 vs 0.364 | 1.25 vs 1.75 |

**Both directions reverse under the printed coding.** Counting the other allele restores the directions but still gives different values (1.750 vs 1.091 and 1.313 vs 1.636). The discussion uses the word frequency for values above one. We interpreted them as mean copies per person, consistent with the methods. Resolving the conflict requires the allele coding and group summaries used for the analysis.

The main table lists 29 variants while the methods describe 30. Two other rows, rs6295 and rs10042486, give group counts summing to 9/16/13 against a printed total of 13/16/9. For rs6561333 only 17 of 22 controls are represented, possibly due to missing values. [All counts](kautzky_counts.csv)

### Which PET interactions pass correction?

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7138849/#Tab3) reports interactions between diagnosis, brain region and genotype. The authors specify p ≤ .001 after accounting for multiple tests. Using the upper tail of F with 49 and 1,666 degrees of freedom gives the following results.

| Variant | F | Printed p | Recalculated p | Meets threshold |
|---|---:|---:|---:|---|
| rs1328684 | 1.61 | .001 | .00508 | No |
| rs130058, table | 9.49 | <.0001 | <.0001 | Yes |
| rs130058, Results text | 1.67 | <.0001 | .00272 | No |
| rs6313 | 2.38 | <.0001 | <.0001 | Yes |
| rs1843809 | 2.08 | <.0001 | <.0001 | Yes |

Allowing ±.005 for rounding F leaves every decision unchanged. The rs1328684 result remains nominally significant at .05. For rs130058 the original model output is needed to choose between conflicting statistics. [Recalculated probabilities](kautzky_tests.csv)

These checks concern the biological interpretation of the PET results. They do not recalculate the separate 82% classification result from repeated cross-validation on 38 adults, or establish that a scan was altered.

## Aster et al. (2022) · Dopamine transporter SPECT and methylphenidate

We read the centers of 50 plotted markers across [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9046584/#F5) and [Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9046584/#F6). The same participants contribute to multiple panels. The two symptom plots show 13 points each and the task plots show 12 each. All four correlations reproduce within .01.

| Change in binding vs outcome | Reported r | Plot estimate | Two-sided p | p range omitting one point |
|---|---:|---:|---:|---:|
| Striatum vs externalizing symptoms | .68 | .682 | .010 | .003–.055 |
| Right caudate vs externalizing symptoms | .70 | .695 | .008 | .001–.043 |
| Striatum vs correct choices | −.45 | −.451 | .141 | .105–.244 |
| Right caudate vs correct choices | −.54 | −.536 | .073 | .047–.147 |

The right caudate symptom association stayed below .05 in every single-point omission. The striatal symptom result crossed .05 when the upper-right point was omitted. The right caudate task result crossed in the other direction once. These exploratory checks measure sensitivity to individual observations. There is no basis here to discard those observations. Pixel rounding matters near .05 and the ranges do not correct for multiple comparisons.

The main on/off medication comparison also fits the reported test statistic. A two-sided t of −4.12 with 11 degrees of freedom gives p about .0017, consistent with .002. The [single-subject scan pair](https://pmc.ncbi.nlm.nih.gov/articles/PMC9046584/#F3) cannot authenticate the original scans or establish the group effect on its own.

## Reproduction

Run `python molecular_imaging.py` with the [PET article XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7138849.1/PMC7138849.1.xml) in `cache/PMC7138849/`. The [script](molecular_imaging.py) reads Tables 1 and 3. The alternative F of 1.67 comes from the Results paragraph above Table 3.

[Marker coordinates](aster_points.csv) are consecutive x,y pixel pairs from the top left of the original [708 × 221](https://pmc-oa-opendata.s3.amazonaws.com/PMC9046584.1/fpsyt-13-804730-g0005.jpg) and [708 × 209](https://pmc-oa-opendata.s3.amazonaws.com/PMC9046584.1/fpsyt-13-804730-g0006.jpg) JPEGs. We checked marker centers visually where they overlap lines. Pearson correlation is invariant to positive linear rescaling, so we negate image y and use x directly. In the [results](aster_correlations.csv), omission zero uses every point. Other indices refer to pairs in the input row, starting at one. Run `python -m unittest test_molecular_imaging` offline.
