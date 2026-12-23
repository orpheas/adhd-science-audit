# Two individual coordinates drive the right caudate overlap

**The dyslexia coordinate at the exact shared location came from a group difference that did not survive correction for multiple comparisons.** With every study retained, removing that one coordinate eliminated the nearby overlap in our independent analysis. Removing only the closest ADHD coordinate did the same.

## What the original studies reported

[Tamboer et al. (2015), Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4565889/#Tab2) lists the right caudate at MNI (10, 14, 8) as the **center of gravity** of a 377-voxel region. The authors call these group differences nonsignificant trends, using uncorrected p < .05 and more than 200 voxels. All 11 coordinates match the [McGrath and Stoodley supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/) in order and direction, three in file 5 and eight in file 6. The review explicitly allowed studies with different correction thresholds.

The review also cites a significant correlation of .61. That result links a behavioral measure to right caudate volume **within the dyslexia group**, adjusting for age, gender and handedness. It does not show that the groups differed. The paper reports .56 without those covariates.

The [input counts](ale_inputs.csv) agree with Tamboer (37 dyslexic students and 57 controls) and the [Yang abstract](https://pubmed.ncbi.nlm.nih.gov/19013775/) (57 children with ADHD and 57 controls). The model inputs use 37 and 57 respectively, matching the clinical groups. Yang was published in 2008 and labeled 2007 in the supplement. We verified the ADHD coordinate against the review text and file 7 only. The abstract does not establish its original statistical threshold.

## Removing one coordinate at a time

| Input removed | Remaining coordinates in that map | Change in continuous score at (10, 14, 8) | Largest shared cluster touching the 10 mm neighborhood |
|---|---:|---:|---:|
| None | 81 dyslexia, 128 ADHD | — | 14 voxels |
| Tamboer (10, 14, 8) | 80 dyslexia | Down >99.99% | 0 |
| Yang (10, 12, 7) | 127 ADHD | Down 98.48% | 0 |

We selected these two locations because the authors identified them as closest. We kept the other seven Tamboer and five Yang coordinates, all 41 input blocks and all sample sizes. The percentages describe changes in [continuous modeled scores](CAUDATE.md) at a selected location. They do not measure changes in brain volume or a study’s share of participants.

Separate NiMARE fits used the [same spatial check](CAUDATE_EXTENT.md) at uncorrected p < .005 in both maps. One or two shared voxels remained elsewhere after each removal. No face-connected group reached seven voxels. This targeted sensitivity check supports an exploratory interpretation. It cannot reproduce the original corrected conjunction, establish that either input was inappropriate or authenticate MRI scans.

[Results CSV](caudate_focus.csv) · [Code](caudate_focus.py). Run `python caudate_focus.py` with NiMARE 0.22.1. To repeat the table comparison, supply the [Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4565889/fullTextXML) as the first argument with the original supplement text files in the local cache.
