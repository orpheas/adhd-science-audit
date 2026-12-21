# A second visual screen of ADHD imaging papers

**No convincing instance of misleading duplication emerged from 53 new candidates.** Two matches linked different papers. Both aligned anatomy on a slice marked 10, with different colored results. The other 51 matches were within papers, including repeated labels, common backgrounds, adjacent panels and scatterplots displaying subsets.

## Scope and reproducibility

We located 138 published figures from 34 papers reviewed in the ADHD-200, diffusion, structural, resting-state, task and reward reports. Of those, 44 were already in the earlier screen. We added 94 figures from 24 papers, bringing the library to 569 figures across 162 papers. These include plots and diagrams. Eight figures came from publisher versions served by PMC for the same PubMed records (22262882 and 26109476). We did not assume pixel identity between manuscript and publisher versions.

We inspected overview sheets of all 94 additions, paired crops for every candidate and selected source images. No additional full grayscale frame matched another after size normalization. The feature search includes mirrored views and within-image matches. It can miss small, featureless or heavily altered areas. Its candidate count is not an estimate of misconduct. We did not authenticate individual scans.

- [Source manifest](followup_sources.csv) records image identifiers and SHA-256 digests. The search library starts with nonempty hashes from [the original manifest](imaging_sources.csv), followed by rows with prior = 0 in the new manifest.
- [Candidate pairs](followup_hits.csv) use zero-based library indices. Boxes give normalized left, top, right and bottom coordinates. [Visual notes](followup_review.csv) use zero-based candidate indices.
- With the project XML and figure cache, run `python followup_figures.py` to refetch the additions and `python followup_scan.py` to recompute matches with OpenCV 4.11.0.86. Preserve the frozen CSVs when comparing reruns. Changes in sources, software or image order can change nearest neighbors. The earlier 192 matches remain a separate frozen screen.

## What matched across papers?

Candidates 8 and 18 link [Rubia Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3139835/#fig3) and [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3139835/#fig1) to [Ellison-Wright Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2453122/#F1). Reflection aligns anatomical landmarks around the ventricles. Ellison-Wright shows a red region with yellow crosshairs. The Rubia panels show different orange and yellow patches with different extents and positions. The similarity is consistent with shared anatomical reference imagery. It does not show that the statistical maps or participant data were reused.

## Reconstructing two scatterplots

We read the centers of the 25 marks in each left panel of [Fassbender Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4721585/#F3) and [Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4721585/#F4). The legends distinguish 12 ADHD and 13 control marks. Pearson correlation is invariant to positive linear changes of scale, so we used pixel coordinates with the vertical axis reversed.

| Plot | Published pooled r | Estimated pooled r | Published ADHD r | Estimated ADHD r | Estimated control r |
|---|---:|---:|---:|---:|---:|
| Variability and activation | .53 | .529 | .73 | .724 | −.545 |
| Change in variability and activation | .52 | .520 | .59 | .582 | .136 |

All four published values are within .01 of our estimates. This supports consistency of the plots and text while leaving the [behavioral table questions](TASK_FMRI.md) unresolved.

As an exploratory check, we compared independent correlations with Fisher’s transformation. Approximate two-sided p-values were .00089 and .25. Omitting one point at a time gave ranges .00008–.010 and .023–.397 respectively. The second comparison is sensitive to individual observations. These post hoc calculations assume independent groups, use approximate coordinates and do not adjust for region selection or multiple tests. They are not confirmatory evidence of a diagnosis effect. Run `python scatter_check.py` to reproduce them without the image cache.
