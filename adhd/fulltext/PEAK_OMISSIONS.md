# Which published locations depend on individual papers?

**Six of 11 matched dyslexia locations lost their nearby cluster when we removed one study, Tamboer.** Both caudate locations were among them. On the ADHD side, no single omission lost more than two of the six matched locations. This comparison concerns reduced gray matter in each group separately.

We checked all 23 locations in Tables 2 and 3 of [McGrath and Stoodley](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/). In the full independent maps, 11 of 12 dyslexia and 6 of 11 ADHD locations had a qualifying cluster within 2 mm. The six other locations already missed that criterion and cannot count as losses. [Baseline comparison](CAUDATE_EXTENT.md)

## Which omissions caused a loss?

Each listed paper was removed separately. Cluster numbers refer to the original tables. Every matched location was sensitive to at least one removal, although most removals preserved each location.

| Dyslexia, Table 3 | Publication whose removal broke the match |
|---|---|
| 1 | Xia |
| 2 | Liu or Siok |
| 3 | Brambati or Kronbichler |
| 5 | Jednorog |
| 6, 7, 9, 10, 11, 12 | Tamboer |
| 8 | Silani |

[Tamboer’s group differences](CAUDATE_FOCUS.md) were uncorrected trends. Without that publication the closest qualifying regions were 18.4–79.0 mm from the six locations. The previously unmatched location 4 gained a match in this refit. The six losses therefore represent a net decline from 11 to 6 matches. Refitting changes the reference distribution as well as the spatial evidence.

| ADHD, Table 2 | Publication whose removal broke the match |
|---|---|
| 1 | Johnston or Van Wingen |
| 2 | Brieber or Johnston |
| 3 | Overmeyer or [Roman-Urrestarazu](ROMAN_ATLAS.md) |
| 4 | He or Iannaccone |
| 5 | Brieber or Sasayama |
| 7 | Carmona or Sasayama |

## How sensitive is this to our definition?

We refit the two complete maps and omitted each publication in turn (15 dyslexia and 21 ADHD). We tested the published coordinates against uncorrected p < .001 with at least seven connected 2 mm voxels, interpreting the stated size of 50 as mm³. Changing face connectivity to allow edges and corners gave the same losses. Widening the matching radius to 10 mm preserved one additional match among those listed above, ADHD cluster 1 without Johnston (nearest distance 6 mm). Each ADHD location still lost its match in at least one run.

These exploratory checks measure stability at selected locations. Removing a paper reduces information. A lost match does not establish that the original study was wrong or that a whole region lacks an effect. We did not reproduce the original software or a corrected conjunction.

[All refits](peak_omissions.csv) · [Code](peak_omissions.py). Run `python peak_omissions.py` with NiMARE 0.22.1 and the [frozen inputs](CAUDATE.md). The size column counts the entire largest cluster touching the 2 mm sphere, including subthreshold sizes. Distance is to the nearest voxel in any cluster meeting the size rule.
