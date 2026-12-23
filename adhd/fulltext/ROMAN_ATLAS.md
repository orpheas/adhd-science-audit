# Do the published caudate coordinates match the anatomy?

**Neither reported peak falls in the caudate in three reference atlases.** [Roman-Urrestarazu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4854937/#Fig1) describe two structural MRI clusters as left and right caudate and use structural results to guide their working-memory analysis. The discrepancy matters for localization and reuse of the coordinates. We cannot tell from the text which voxels the authors actually analyzed.

| Published MNI point (mm) | AAL | Neuromorphometrics | Harvard–Oxford | Distance to nearest caudate voxel across atlases |
|---|---|---|---|---:|
| Left (−18, −40, 22) | Unassigned | White matter | Lateral ventricle | 14.1–19.0 mm |
| Right (16, −32, 42) | Midcingulate | Medial precentral | Precentral | 20.4–23.8 mm |
| Separate review overlap (10, 14, 8) | Right caudate | Right caudate | Right caudate | 0–0.9 mm |

The atlases disagree on the alternative labels. Harvard–Oxford gives both published points 0% caudate probability versus 94% at the comparison point. Atlas boundaries and templates vary. Peak coordinates alone cannot establish cluster extent. A reporting error, coordinate conversion or other explanation needs checking against the original statistical maps and region masks. This finding provides no evidence of scan manipulation. A Europe PMC title and author correction search and linked article metadata identified no matching correction.

## What reached the later review?

Both triples match [McGrath and Stoodley’s Additional file 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/) exactly. Its Table 2 labels a nearby peak (16, −32, 44) **right cingulate**. In our strict single-map check, omitting Roman-Urrestarazu moved the nearest qualifying cluster from 0 to 30 mm away from that review peak. Omitting Overmeyer separately also broke the match. This concerns a different location from the ADHD–dyslexia overlap.

The study’s Table 1 lists 49 ADHD participants and 34 controls for structural MRI. Table 2 lists 21 and 23 for functional MRI. The review’s structural input uses 21, matching the functional subgroup. We tried 34, the smaller structural group, as a sensitivity check. The nearby cluster grew from 19 to 22 voxels. All 11 ADHD locations kept their original pass/fail classification. This change alone does not resolve the anatomical discrepancy.

## Reproduce

Use the [AtlasReader 0.3.2 wheel](https://pypi.org/project/atlasreader/0.3.2/) and NiMARE 0.22.1 environment. Extract the wheel and run `python roman_atlas.py path/to/atlasreader/data/atlases`. We applied each inverse NIfTI affine, rounded to the nearest grid point and used the assigned label or highest Harvard–Oxford probability. Distances are Euclidean distances from the original point to voxel centers in either caudate, requiring at least 25% probability in Harvard–Oxford. Run `python -c "from roman_atlas import sample_check, write; write('roman_sizes.csv',sample_check())"` for the two sample-size fits using the [same cluster rule](PEAK_OMISSIONS.md).

[Atlas readings](roman_atlas.csv) · [Size comparison](roman_sizes.csv) · [Code](roman_atlas.py)
