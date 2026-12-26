# Does the choice of coordinates change an ADHD brain map?

**One additional coordinate produced a new 44-voxel cluster in an independent ADHD analysis.** The coordinate sits 2 mm from another study’s result. Removing that second study eliminated the local cluster. This is a material difference for that location. It did not change which of the 11 published ADHD reduction peaks we matched, or the size of the shared right caudate cluster.

We compared [McGrath and Stoodley’s Additional files 4–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/) with the [Liloia et al. supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC9599506/). The studies used different methods. A difference between their input lists does not by itself establish an error.

## What changed in the refits?

Liloia’s Sasayama file includes (6, 18, −16) and (12, 54, −22) beyond the 12 reduced gray matter locations in the earlier supplement. The earlier block specifies adjustment for oppositional defiant and conduct disorders. We have not established whether the two lists represent the same adjusted contrast.

| Change to the earlier ADHD inputs | Qualifying cluster near (6, 18, −16) at p < .001 | At p < .005 |
|---|---:|---:|
| None | 0 | 19 |
| Substitute the later Kappel child coordinate | 0 | 19 |
| Add only (6, 18, −16) | 44 | 72 |
| Add only (12, 54, −22) | 0 | 19 |
| Add both, with or without the Kappel substitution | 44 | 72 |
| Add only (6, 18, −16) and omit Moreno-Alcázar | 0 | 0 |

The nearest pre-existing coordinate, (6, 18, −14), comes from [Moreno-Alcázar](https://pubmed.ncbi.nlm.nih.gov/27318593/). We chose the comparison location after inspecting the inputs. The result is exploratory. The whole ADHD map went from six to seven qualifying clusters at the stricter cutoff with both additions. The baseline and all variants had zero shared voxels in a cluster containing the exact right caudate peak at the strict cutoff and 14 there at the relaxed cutoff.

We kept NiMARE 0.22.1 and the [previous spatial rule](PEAK_OMISSIONS.md) fixed. Entries are whole cluster sizes in 2 mm voxels for face-connected groups of at least seven voxels touching a 2 mm radius around the chosen point. Zero means no group qualified. Thresholds are uncorrected. We did not reproduce Liloia’s PSI-SDM analysis or a corrected conjunction. The dyslexia comparison map was held fixed.

## Comparing the complete lists

We paired coordinates within disorder, experiment subgroup and direction. The earlier list has 246 locations. The later one has 249 and nine separate no-peak files. The following categories account for every earlier entry.

| Comparison | Count |
|---|---:|
| Identical numbers, later file labeled MNI or Brett | 185 |
| Identical numbers, later file labeled Talairach | 18 |
| Different numbers consistent with a Lancaster conversion | 32 |
| Different numbers consistent with a Brett conversion | 8 |
| Remaining differences | 3 |

The 18 unchanged triples in Talairach-labeled files are from Lim, Brown, Silani and Vinckenbosch. The earlier review describes MNI harmonization. Identical numbers across differently described spaces require verification before treating them as spatial matches. The 185 raw matches likewise do not validate the coordinate system or effect estimates.

For nonidentical Talairach entries we projected earlier coordinates back to Talairach using the [Lancaster transform](https://doi.org/10.1002/hbm.20345) for SPM or other software according to the later file names. We used the piecewise Brett transform for Evans because it fit all eight points across four blocks. We accepted Euclidean residuals up to 0.02 mm to allow for rounding. This identifies compatible conversions, not the software actually run.

- Kappel children changed from (48, −23, 9) to (41, −27, 11), 8.31 mm apart. The [primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4483558/) links a supplement we could not retrieve. We cannot adjudicate the two triples.
- Van Wingen changed from (−2, −15, 5) to (−2, −15, −5). This changes the z coordinate by 10 mm in an increased gray matter contrast outside the refits.
- Hoeft’s (70, −20.02, 14.07) differs from (67, −22, 16) by 3.46 mm after our SPM conversion. The other five pairs fit that conversion. [Hoeft’s original methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC1820738/) describe mni2tal. The intended conversion needs verification.

The three additional entries are the two Sasayama reductions and one Moreno-Alcázar increase at (−8, 12, −2). The increase was outside the tested contrast.

## Separate primary table check

[Kappel Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4483558/#nsu135-T1) prints t(34) = .44 with p < .001 for years of education in adults. That t gives two-sided p ≈ .663. Using 20 controls (12.1 ± 1.41) and 16 adults with ADHD (9.69 ± 1.89) as means and standard deviations gives pooled t ≈ 4.38 and p ≈ .00011. The summaries support the stated significance. This appears limited to the reported statistic and does not resolve the imaging coordinates.

## Reproduce

Run `python cross_inputs.py /path/to/dysrom.zip` with the [later archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC9599506.1/brainsci-12-01367-s001.zip) and original text supplements in the cache. [Comparison ledger](cross_inputs.csv) uses the leading number for direction (+1 increase, −1 reduction). Run `python cross_refit.py` with the [frozen inputs](CAUDATE.md). In the [refit ledger](cross_refit.csv), Sasayama codes 0, 1, 2 and 3 mean neither, first, second and both additions. Kappel and Moreno omission flags are binary. Locations 1–11 refer to Table 2, and extra denotes the chosen sensitivity location.

[Comparison code](cross_inputs.py) · [Refit code](cross_refit.py) · [Tests](test_cross_inputs.py)
