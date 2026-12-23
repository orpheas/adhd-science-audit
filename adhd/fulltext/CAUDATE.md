# Does the right caudate overlap depend on individual studies?

[Single-coordinate tests and source table verification](CAUDATE_FOCUS.md)

[Follow-up with cluster filtering and the stricter cutoff](CAUDATE_EXTENT.md)

**Yes, in this independent sensitivity analysis.** We rebuilt the two reduced gray matter maps from [McGrath and Stoodley’s published coordinates](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/). Removing either the Yang ADHD paper or the Tamboer dyslexia paper left no location within 10 mm of the reported peak that cleared the authors’ lenient input cutoff in both maps. The other 34 single-paper omissions retained local overlap.

This qualifies a specific exploratory finding. The authors reported no significant overlap under their stricter input threshold. They identified Yang and Tamboer as the closest studies and presented the result as hypothesis-generating. Neither study is shown to be erroneous by this analysis.

## What changed when we removed a paper?

The peak was fixed at the published MNI coordinates (10, 14, 8) mm. Each p-value below is an **uncorrected, single-map** estimate at that location. The final column counts 2 mm grid voxels within a 10 mm radius where both maps have p < .005, before any cluster filtering. The radius is our sensitivity check.

| Inputs | ADHD p | Dyslexia p | Nearby voxels meeting both cutoffs |
|---|---:|---:|---:|
| All published blocks | .00155 | .000246 | 14 |
| Omit Yang ADHD | .376 | .000246 | 0 |
| Omit Tamboer dyslexia | .00155 | 1.000 | 0 |
| Omit both Villemonteix comparisons | .00148 | .000246 | 14 |
| Restrict both maps to brain-volume-adjusted studies | .000640 | .000178 | 14 |

**Shared controls had a different effect.** The [two comparisons sharing 24 controls](IMAGING_INPUTS.md) made no visible difference to local overlap under this check. Removing them addresses a counting concern. It leaves the sensitivity to Yang and Tamboer unresolved. The broader volume-adjusted subset also retains both of those studies.

## Scope of the reconstruction

We used the authors’ Additional files 6 and 7, containing 81 dyslexia and 128 ADHD coordinates. The 41 experiment blocks represent 15 dyslexia and 21 ADHD publications in these directions. We grouped related blocks by publication within each file, so omitting a paper removes all of its subgroups together. Each refit leaves the other literature unchanged. Yang in the ADHD file is the study labeled 2007 in the supplement ([PMID 19013775](https://pubmed.ncbi.nlm.nih.gov/19013775/)), distinct from Yang 2016 in the dyslexia file.

We ran 40 activation likelihood estimation (ALE) fits with NiMARE 0.22.1, the 2 mm ALE brain mask, the published Subjects values and approximate null distributions. These include two full maps, two volume-adjusted maps and 36 omission maps. The saved whole-mask counts show that some isolated overlap remains elsewhere. A voxel count is neither a corrected probability nor a cluster volume. We did not reproduce GingerALE’s cluster filtering or the authors’ 5,000-permutation false discovery rate conjunction test. The tests here measure sensitivity at an already selected location.

A second calculation evaluated continuous Gaussian kernels at the original coordinates without snapping them to the voxel grid. We used the sample-size formula in [NiMARE’s ALE utilities](https://github.com/neurostuff/NiMARE/blob/0.22.1/nimare/meta/utils.py), taking the largest contribution per block and combining blocks as one minus the product of their complements. At the peak, the smaller of the two scores was .008485, close to the published .00848. Omitting Yang reduced that score to .000129 and omitting Tamboer reduced it below .000001. This is a descriptive check. It uses the same inputs and cannot validate the original corrected significance.

## Reproduce

- [Coordinates](caudate_points.csv) are reformatted from McGrath and Stoodley (2019), Additional files 6 and 7, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Block numbers refer to the spreadsheet rows in [the input ledger](ale_inputs.csv).
- [All 40 fits](caudate_checks.csv) include the continuous scores, NiMARE peak statistic and voxel counts. File 6 denotes dyslexia and file 7 ADHD. Each row’s p-value refers to its own file.
- Run `python -m unittest test_caudate` to check the saved results and recalculate the continuous peak scores. For full refitting install `nimare==0.22.1` in a separate Python 3.12 environment and run `python caudate.py`. Add `--extract` only to regenerate the coordinate CSV from the original cached supplements.
