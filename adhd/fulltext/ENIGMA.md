# Rank 47 · What can the MRI data rule out?

[Hoogman et al. full manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC5933934/) · [Corrected publisher appendix](https://ars.els-cdn.com/content/image/1-s2.0-S2215036617300494-mmc1.pdf) · [Correction record](https://doi.org/10.1016/S2215-0366(17)30213-4)

**The data support several small average differences in brain volumes. They leave open whether differences persist into adulthood and whether stimulants affect brain volume.** The manuscript’s discussion acknowledges limitations of the cross-sectional design. Its categorical statements about adults and medication go beyond what these comparisons can establish.

## Adults and children

[Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5933934/#T4) reports almost the same amygdala difference in children (d = −0.18) and adults (−0.14). The adult interval is −0.27 to −0.01, with nominal p = .03. Only the child result passes the paper’s multiple-testing threshold. The [discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5933934/#P30) describes adult differences as absent. The direct linear age-by-diagnosis test for the amygdala gives **p = .67** in supplementary Table 7. A difference in significance between age groups cannot establish that the effect changes with age.

We checked three questions separately.

- **Which group comparisons pass?** The archived methods give .156 and the table notes give .0156. Applying Benjamini–Hochberg at 5% to all 32 printed p-values retains the same 13 comparisons as .0156. Six are overall, six in children and one in adolescents. The largest retained p is .012. No adult comparison passes.
- **Does the association change with age?** In supplementary Table 7, only the hippocampus has nominal evidence of a linear interaction (p = .03). None passes a separate 5% false discovery rate check across eight interactions. Approximate contrasts using the three age strata give a similar pattern. For hippocampus, d is −.12, −.24 and +.06, with an approximate omnibus p = .015. For amygdala the omnibus p is .86. These tests cannot exclude nonlinear effects. The exploratory curves compare different people at different ages.
- **How small can we say the adult effects are?** As a sensitivity check, a two-sided equivalence test at 5% would require the adult 90% interval to lie entirely within a chosen margin. None of eight intervals fits inside ±0.10 SD. At ±0.20 SD, six fit, with amygdala and accumbens still outside. These are illustrative margins. They have no established clinical meaning. We used sample sizes and standardized effects, approximating variance by 1/n₁ + 1/n₂ + d²/[2(n₁+n₂−2)]. These are independent-group approximations to adjusted estimates. We retained the [archived fields](hundred_mri.csv) and treated missing decimal points in d as hundredths only for these calculations.

## Stimulant exposure

[Table 5 and its footnote](https://pmc.ncbi.nlm.nih.gov/articles/PMC5933934/#T5) distinguish 799 people off stimulants at scanning from the 82 with documented lifetime nonuse. Of the 799, 152 had used stimulants and 565 lacked lifetime information. Excluding current users cannot isolate a never-treated group.

The direct amygdala comparison included **80 never-users and 590 ever-users** (p = .41). With independent groups and equal residual spread, the standard error in SD units is roughly √(1/80 + 1/590) = .119. Even an estimate centered at zero would have an approximate 95% interval spanning ±.234. A two-sided .05 test in this simplified design has about 36% power for a difference of .19 SD, the size of the paper’s overall amygdala case-control estimate. That value is a scale benchmark, not an expected treatment effect. This calculation does not recover the fitted mixed model. Exposure was observational and treatment selection can confound the comparison. The defensible conclusion is that this analysis detected no association with lifetime exposure. It cannot rule out a modest medication effect in either direction.

## Reconstructing the site analysis

We calculated [167 standardized site differences](enigma_sites.csv) from adjusted means and SDs in supplementary Table 4. We divided case minus control means by the pooled within-site SD using Table 2 enrollment counts. Two case-only sites were ineligible and NIH lacked thalamus measurements. We fitted an intercept-only random-effects model by restricted maximum likelihood for each outcome. The paper used site regression statistics and region-specific samples. Enrollment counts are proxies and the intervals below are approximate.

| Volume | Pooled participant d, Table 3 | Published site d, sTable 6 | Reconstructed site d (95% interval) |
|---|---:|---:|---:|
| Accumbens | −.15 | −.11 | −.109 (−.213, −.006) |
| Amygdala | −.19 | −.15 | −.153 (−.256, −.050) |
| Caudate | −.11 | −.11 | −.107 (−.184, −.030) |
| Hippocampus | −.11 | −.05 | −.052 (−.163, .059) |
| Pallidum | .00 | .01 | .008 (−.065, .081) |
| Putamen | −.14 | −.11 | −.116 (−.190, −.042) |
| Thalamus | −.03 | −.02 | −.022 (−.106, .061) |
| Intracranial | −.10 | −.12 | −.117 (−.197, −.038) |

All eight estimates are within .01 SD of the reported site results. The hippocampal and accumbens differences miss the site analysis’s corrected threshold, as the authors report. The amygdala, caudate, putamen and intracranial comparisons stay below nominal .05 after every single-site omission. At .05/8 they pass in 12, 6, 17 and 14 of 21 omissions respectively. The caudate estimate is especially close to the cutoff. These counts describe sensitivity to site weights and rounding. They are dependent checks on the same data.

## Symptoms and caudate volume

We digitized [16 site estimates and interval endpoints](enigma_caudate.csv) from supplementary Figure 5 (PDF page 70). The source image is 959 × 642 pixels. We calibrated the horizontal axis using −.8 at x = 276 and +.8 at x = 783, then transformed correlations to Fisher z. We estimated standard errors from the transformed interval widths divided by 3.92 and pooled with DerSimonian–Laird random effects. The reconstructed correlation is +.078 (95% interval .015 to .141), consistent with the authors’ nominal +.08. Leaving out Aachen gives +.066 (−.001 to .132), close enough to zero for digitization to matter. The authors already treat the overall finding as nominal. Supplementary Table 9’s childhood caudate estimate of −.07 lies outside its printed interval of −.02 to +.17. The plot covers all ages and cannot resolve the childhood sign.

Run [enigma_age.py](enigma_age.py) and [enigma_sites.py](enigma_sites.py) with Python and SciPy. The appendix identifies itself as corrected May 8, 2017 (SHA-256 `32480c515a5205ca61e0350db39610fee50abc1faf1357b0e88e2714bdb57d79`). We could not verify the separate notice’s exact edits. We had aggregate results only, without individual scans, treatment histories or model files.
