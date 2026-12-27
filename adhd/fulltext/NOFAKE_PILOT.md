# What survives a change in assumptions?

## Rank 90 · Volkow et al. (2009)

[Methods, Tables 1–2 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2958516/) · [Earlier review](TOP_100.md#rank-90) · [Run with Python and SciPy](pet_sensitivity.py)

The five reported attention correlations all pass the stated p < .006 threshold. The hypothalamus result is sensitive to counting both PET tracers in one family of tests. The pooled analysis cannot establish a relationship between symptom severity and binding **within people with ADHD**. Neither check overturns the separate PET group comparisons.

The authors count four regions × two symptom dimensions. The Methods describe both receptor and transporter measurements. As a sensitivity check, count both together, giving 16 tests and a Bonferroni threshold of .05/16 = .003125. This is a hypothetical choice of family. The protocol and complete list of tests would help establish the intended scope.

Assume two-sided Pearson tests on all 84 SWAN respondents (46 ADHD, 38 controls). Vary each printed correlation magnitude by ±.005 to cover rounding. Signs remain unresolved pending the [correction](https://doi.org/10.1001/jama.302.13.1420-a). The last column is a hypothetical calculation described below.

| PET measure | Printed magnitude | Implied p range | Passes 16-test threshold? | Hypothetical pooled r from group differences alone |
|---|---:|---:|---|---:|
| Accumbens D2/D3 | .35 | .0009214–.0013095 | Yes | −.236 |
| Midbrain D2/D3 | .35 | .0009214–.0013095 | Yes | −.240 |
| Caudate D2/D3 | .32 | .0025581–.0035178 | Depends on rounding | −.240 |
| Hypothalamus D2/D3 | .31 | .0035178–.0047869 | No | −.259 |
| Midbrain DAT | .37 | .0004404–.0006408 | Yes | −.267 |

The hypothalamus p printed as .003 would ordinarily require a value below .0035. The implied lower bound narrowly exceeds this. Check the actual denominator, rounding convention and original output before treating this as an error. The caudate's printed .003 also lacks enough precision to decide against .003125.

**Why pooling matters.** Set the within-group covariance to zero in each group. Use the reported SWAN attention means of −1.5 and 1.6 (both SD 1). Assume the 84 respondents have the same group PET means and SDs as the larger Table 2 sample. The pooled cross-product then equals 38 × 46 / 84 times the product of the two group mean differences. Divide by the geometric mean of the total sums of squares. Group separation alone produces sizable negative correlations in this scenario. These are illustrative values. Actual subgroup estimates require the matched data or stratified summaries.

## Methods worth adopting from [NoFake v0.1.2](https://github.com/LagouSage/NoFake/tree/8b16d823d00d1d2a0130602b74bf0444f703d7e1)

* Use the rounding intervals and sensitivity principles in rounded.py and audit_impact.py to distinguish a reporting discrepancy from a result that changes under a different assumption. Preserve the published analysis alongside the alternative.
* Apply the recovery tests in sensitivity.py to imaging. Introduce known crops, flips and rescalings into copies of published panels. Measure detection and false alarms separately on shared anatomical backgrounds, labels and actual signal overlays. Review candidate matches on the originals.
* For participant spreadsheets, check formulas, shifted rows and rescaled columns across supplements. Resolve unit conversions, repeated measures and shared cohorts first. Never infer fabrication from a pattern match alone.

Only the statistical pilot was performed here. NoFake code was inspected and the calculations were independently implemented. No individual scans or raw scores were available for this check.
