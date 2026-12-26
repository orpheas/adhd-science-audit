# Which optical imaging findings hold up?

**A results paragraph assigns seven brain channels to the wrong comparison relative to the figure, supplement and abstract.** The other checks below distinguish reporting disagreements from results that depend on how many comparisons are considered together. These are checks on published figures and summaries. They cannot establish image manipulation.

## Liao et al. (2024) · Which children showed the differences?

The paragraph describing [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443291/#f3-ap-25-4-485) attributes higher spontaneous activity at channels 22, 38, 39, 41, 48, 50 and 51 to children with ADHD and oppositional defiant disorder (ODD) compared with ADHD alone.

* **Panel d** circles those exact seven channels for ADHD with learning disabilities (LD) versus ADHD alone. Supplementary Table 2 gives nominal p below .05 for all seven.
* **Panel e** shows no circles for ADHD with ODD versus ADHD alone. None of its 52 tabulated comparisons reaches .05. The abstract and discussion agree with this distinction.

The weight of evidence favors a subgroup labeling error in the paragraph. The study included only 14 children with ODD. A null result cannot establish equivalence or settle whether ODD is a separate disorder.

### Does the map match the table?

We transcribed all six panels and matched the channel numbers to [312 comparisons](liao_pairs.csv) in [Supplementary Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443291/#suppl2). The caption defines the circles by two-sample p below .05. **17 additional table entries below .05 lack circles** — ten for LD versus controls and seven for LD versus ADHD alone. We excluded printed .05 values from this count because of rounding. An extra display criterion or a different analysis could explain the omissions.

The [52 four-group tests](liao_anova.csv) give four nominal p values below .05 from the printed F statistics with 3 and 161 degrees of freedom. None survives Benjamini–Hochberg correction across channels at 5% (smallest adjusted p = .443). This sensitivity analysis tests a different question from the pairwise comparisons.

### Can the pairwise and four-group statistics describe the same samples?

Two channels fail a conservative consistency check even allowing rounding. For channel 34 the reported F is .34 and the lower bound is .375. For channel 44 the reported F is .21 and the lower bound is .294. Neither is among the seven disputed channels.

We assumed the same four groups of 90, 37, 14 and 24 at every channel, ordinary one-way ANOVA and unadjusted two-sample tests. Missing observations, different inputs or another model could change the check. We matched the supplementary tables by printed channel number because the two halves appear in different orders.

For reproducibility, let Wᵢ be the within-group sum of squares for group i. The between-group sum of squares equals the sum over pairs of nᵢ nⱼ times the squared mean difference, divided by 165. Substitute the difference as t times its standard error. Before division by 165 the coefficient on Wᵢ for pair i,j is t² times either (nᵢ+nⱼ)/(nᵢ+nⱼ−2) for pooled tests or nⱼ/(nᵢ−1) for Welch tests. Use the smaller coefficient for each term and reduce each absolute t by .005, bounded below at zero. Sum coefficients by group and take the minimum. Multiplying by 161/(3 × 165) gives a lower bound on F because the Wᵢ are nonnegative. We compare it with printed F plus .005.

## Kaymak et al. (2021) · Retinal thickness

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8721295/#t3-pi-2021-0167) compares 38 adults with ADHD and 30 controls. Six of 14 comparisons have printed p below .05. Three remain after Benjamini–Hochberg correction across all 14 at 5% — right temporal, right temporal inferior and left nasal thickness. The two whole-eye means both have adjusted p = .093. If only the two means form the family, both survive at .040. The interpretation therefore depends on which outcomes were primary.

[Tables 4 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8721295/#t4-pi-2021-0167) give 210 correlations across two eyes, seven measurements and 15 outcomes. Seventeen printed p values fall below .05. None survives the same correction across 210 (minimum adjusted p = .35). This supports caution about individual sectors and agrees with the authors’ null conclusion for the whole-eye correlations. We used the captions for eye assignment because Table 5 repeats the right-eye heading.

[Thickness tests](kaymak_eyes.csv) · [Correlation results](kaymak_correlations.csv)

## Cui et al. (2024) · Activation and connectivity have different support

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11651133/#t0002) lists 15 activation results passing the authors’ false discovery rate criterion. [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11651133/#t0003) lists four GO and 15 NOGO connections, explicitly exploratory and uncorrected. The subsequent factor analysis mentions 18 indicators. Which of the 19 entries entered that analysis is unclear.

Forty channels allow 780 distinct pairs per condition. If all were screened, a two-sided Bonferroni threshold of .05/780 is .0000641. With 84 degrees of freedom from 52 and 34 children, even the strongest listed connection (NOGO, channels 31 and 15, t = 4.01) gives about .000131. None clears this conservative benchmark. The tested pair set and exact degrees of freedom need confirmation. This check leaves the separate activation findings intact.

[Connectivity rows](cui_links.csv)

## Reproduction

Run [optical_checks.py](optical_checks.py) with SciPy and version 1 XML files under `cache/PMC<number>/PMC<number>.1.xml` for 11443291, 8721295 and 11651133. Figure 3 circles were read from the [published JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC11443291.1/ap-25-4-485_f003.jpg). The correction families are audit choices. Run `python -m unittest test_optical_checks` offline against the committed data.
