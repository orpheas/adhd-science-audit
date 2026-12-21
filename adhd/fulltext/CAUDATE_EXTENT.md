# How much shared gray matter evidence survives the cluster rule?

**The right caudate overlap depends on relaxing the cutoff and on two individual papers.** In our independent reconstruction of [McGrath and Stoodley (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/), the prespecified cutoff left one isolated shared voxel. The authors’ exploratory cutoff produced one connected region of 14 voxels (112 mm³) containing the published peak. Removing either Yang (ADHD) or Tamboer (dyslexia) eliminated that region. Every other single-paper omission retained all 14 voxels by count.

This supports treating the overlap as exploratory, as the authors did. These are intersections of uncorrected maps. The numerical match to the reported k of 112 cannot establish corrected significance. This check provides no evidence of image manipulation.

## Shared clusters near MNI (10, 14, 8)

| Inputs | Largest nearby cluster at p < .001 | At p < .005 |
|---|---:|---:|
| All studies | 1 | 14 |
| Both maps restricted to volume-adjusted studies | 2 | 14 |
| Omit Yang 2007 | 0 | 0 |
| Omit Tamboer 2015 | 0 | 0 |

Counts are in 2 mm isotropic voxels. The paper gives a minimum size of 50 without an explicit unit in the threshold description. Tables 2 and 3 include clusters of 56 mm³, so we interpreted 50 as mm³, requiring at least seven voxels (56 mm³). A 50-voxel minimum would require 400 mm³ and exclude even the full exploratory overlap. The adjusted analysis here gives 112 mm³ versus the paper’s k of 120.

We intersected the two whole-brain maps and counted connected groups touching a 10 mm sphere around the reported peak, including their full extent outside the sphere. Any connected group of seven shared voxels necessarily belongs to a group of at least seven in each input. Both face adjacency and allowing edges and corners gave the same pass/fail results. Across all 38 comparisons, no shared cluster anywhere reached seven voxels at the strict cutoff.

## How closely did the individual maps agree?

At p < .001, **22 of 23** reported peaks for reduced gray matter lay within 2 mm of a passing voxel in the corresponding map. After requiring seven face-connected voxels, **17 of 23** remained within 2 mm (6 of 11 ADHD and 11 of 12 dyslexia). Distance measures proximity to any qualifying voxel, without requiring identical local maxima or cluster boundaries.

- Five peaks fell in smaller groups. ADHD Table 2 clusters 6, 8, 10 and 11 contained 5, 3, 1 and 4 voxels respectively in our fit. Dyslexia Table 3 cluster 4 contained 5.
- ADHD cluster 9 at (28, 70, −2) is present in the Bralten input but outside NiMARE’s ALE brain mask. We cannot evaluate that exact location with this mask. This does not establish a coordinate error in the paper.

## Reproduce

Run `python caudate_extent.py` with NiMARE 0.22.1 using the [same inputs and 40 fits](CAUDATE.md). We transcribed the reduced gray matter peaks from Tables 2 and 3 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The analysis does not implement GingerALE’s 5,000-permutation FDR conjunction or inspect raw scans.

- [All intersections](caudate_extent.csv) report shared voxel totals, whole-mask cluster counts at seven voxels or more, largest nearby size and size at the exact peak. File 6 denotes dyslexia and 7 ADHD. Omission runs keep the other map intact.
- [Peak comparisons](caudate_peaks.csv) show distances before and after filtering. Off-grid coordinates have no exact mask voxel.
