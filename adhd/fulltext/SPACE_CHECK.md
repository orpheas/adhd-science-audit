# Coordinate labels and source thresholds

**All six Lim triples appear unchanged in a file labeled MNI even though Lim’s Table 3 labels them Talairach.** A sensitivity analysis moving these coordinates changed the ADHD map, while the shared right caudate result held steady.

[Lim’s methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3656087/) describe preprocessing in MNI space. [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3656087/#pone-0063660-t003) explicitly labels the reported numbers Talairach. [McGrath and Stoodley](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/) describe converting Talairach locations to MNI. Their file 7 starts with MNI but retains all six printed triples. [Liloia’s Table S1 and input file](https://pmc.ncbi.nlm.nih.gov/articles/PMC9599506/) label them Talairach. The [journal correction](https://journals.plos.org/plosone/article?id=10.1371/annotation/35f1ffa1-6f3f-42d7-8dc8-e8db569055ed) covers Figures 3–5, leaving Table 3 unresolved. Without the original coordinate export, either label could be mistaken.

## What changed when we refit the maps?

We treated the 18 [identical triples with Talairach labels](CROSS_INPUTS.md) as Talairach and applied the inverse Lancaster SPM transform. The six Lim locations moved 3.9–8.6 mm. For Brown, Silani and Vinckenbosch we used the later review’s labels as a sensitivity assumption. Of the 18 locations, 16 concern reduced gray matter and enter these fits. The other two are increases.

| Input scenario | Whole-map clusters | Published reduction locations matched |
|---|---:|---:|
| ADHD as supplied | 6 | 6/11 |
| Convert six Lim points | 7 | 6/11 |
| Keep only Lim’s two bold corrected points, with or without conversion | 8 | 8/11 |
| Dyslexia as supplied | 13 | 11/12 |
| Convert Brown, Silani and Vinckenbosch | 14 | 10/12 |

Lim identifies only the cerebellar and left inferior parietal results as surviving cluster-wise correction. Removing the other four locations changes the model’s reference distribution. Two previously smaller ADHD regions at Table 2 locations 6 and 8 then reach exactly seven voxels. More matches after removal do not imply stronger underlying evidence. The lost dyslexia match at Table 3 location 8 reflects the Silani conversion. Its nearest qualifying voxel was 2.83 mm away, just outside our 2 mm rule.

All variants left the right caudate overlap at 14 voxels under the relaxed cutoff and no qualifying shared cluster under the strict one. This sensitivity check does not resolve the [separate effect-size question](SDM_INPUTS.md).

## Methods and data

We used the [same independent NiMARE 0.22.1 fits](CAUDATE.md) and [seven-voxel spatial rule](PEAK_OMISSIONS.md). The table uses uncorrected p < .001. The relaxed cutoff is p < .005. Each change was compared with the opposite group’s original map. We also combined the three dyslexia conversions with the two converted Lim variants. We did not reproduce either review’s complete statistical pipeline.

Run `python space_check.py` using the frozen inputs. [18 displacements](space_points.csv) · [Individual maps](space_maps.csv) · [Shared clusters](space_overlap.csv) · [Code](space_check.py)
