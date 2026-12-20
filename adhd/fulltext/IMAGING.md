# ADHD figure audit

**No convincing instance of misleading duplication emerged from 26 visually reviewed matches.** There is one credited reproduction across papers. Avoid counting it as independent evidence. The review covers all six cross-paper matches and 20 selected within-paper matches, prioritizing strong matches, scans and laboratory panels. Another 166 within-paper candidates await review. No raw scans or uncropped laboratory data were authenticated.

## Review log

Numbers are zero-based data rows in [imaging_hits.csv](imaging_hits.csv). Confidence describes the visual explanation. A match can concern text alone. The colored overlays on brain templates carry the result, so background similarity alone has little evidentiary value.

| Across papers | Assessment | Confidence |
|---|---|---|
|4|[Proal Fig. 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3554238/#F1) reappears in [Castellanos Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3272832/#F2). The review explicitly credits reproduction with permission.|High|
|15|Criaud Fig. 2 and Ellison-Wright Fig. 1 share similar mirrored anatomy at z = 10. Red regions differ. Criaud Table 4 gives x = −29, consistent with the left-sided display. Ellison-Wright labels a right-sided result on a template. A common anatomical background is plausible.|Moderate|
|58, 156, 174|Criaud Fig. 2 vs Lam Fig. 1, graphical abstract and Fig. 2 respectively. Similar axial anatomy with differing overlays. The last match is small and less informative.|Moderate for 58 and 156, low for 174|
|188|PMC7268601 Fig. 4 vs PMC9343262 Fig. 1. Matching axis ticks on separate bar graphs.|High|

| Within papers | Assessment | Confidence |
|---|---|---|
|0, 1, 2, 3|Shared genotype chart formatting, axes with different trajectories, path diagram labels and schematic symmetry respectively.|High|
|5|Lam repeats the Fig. 1 map in the graphical abstract.|High|
|6, 7, 8|Two ROC plot comparisons and a scatterplot comparison share plotting elements.|High|
|14|Volkow PET Fig. 2 shows similar anatomy behind distinct tracer patterns.|Moderate|
|17, 33, 38|Common crosshairs or anatomical backgrounds in functional maps and source displays. Colored patterns differ.|Moderate|
|27, 45, 131|Repeated chart labels, including beneath tissue panels in 131.|High|
|52|Aster SPECT Fig. 3 matches the shared medication suffix. Caption describes the same subject seven days apart.|High|
|59|Adjacent SPECT sections in a single case illustrate similar anatomy.|Moderate|
|85, 178|Chart framing and axes recur. The boxes do not isolate repeated experimental imagery.|Moderate|
|146|Ju Fig. 2B–C has similar panel layout with distinct DAT and DRD2 bands. Original blots would be needed to check β-actin provenance.|Moderate for layout only|

## Coverage and replication

Run in adhd/fulltext with the project's PMC XML cache and Pillow. imaging_sources.py selects full-text papers by imaging-related title terms from the first 1,000 impact ranks and the recent sample, including animal model terms, plus the 218 previously decoded figures. See the script for exact expressions. This includes diagrams, charts and reviews. Of 478 selected JPEG/PNG files, three from PMC3350870 were unavailable. The 475 recovered files cover 138 papers including 93 files from 27 citation-ranked papers. Availability and title selection limit generalization.

1. Run `python imaging_sources.py` in a separate copy to refresh [the manifest](imaging_sources.csv). Retain the frozen manifest for replication. Both hit indices address zero-based manifest rows after excluding empty hashes.
2. Run `python imaging_scan.py` with opencv-python-headless 4.11.0.86 and NumPy 2.3.5. Input bytes are checked against SHA-256. The separate exact check hashes dimensions and RGBA pixels with inspect_assets.inspect and yielded 475 distinct hashes.
3. Run `python check_imaging.py` for synthetic controls. Cropping, reflection, 90-degree rotation, scaling, contrast adjustment and a repeated panel were detected. One independent texture pair was negative. These tests do not estimate sensitivity or specificity on real figures.

The scan extracts up to about 450 SIFT features per grayscale image at a maximum side of 1,000 pixels. It queries five FLANN neighbors with and without reflection, excluding same-image points within 40 pixels. Distance must be at most 180 and below 0.76 times the next distance. RANSAC fits a similarity transform within three pixels. Each side needs nine distinct positions after five-pixel rounding and a convex hull of at least 1,200 square pixels. Only the strongest match per unordered pair survives. Boxes are normalized min/max feature coordinates. Small edits, texture-poor bands, additional matches and complex transformations can escape detection. Approximate retrieval may vary across environments. Review IDs apply only to the frozen files.

## Figure credits

The explorer adds toggleable outlines over unchanged JPEGs in comparisons/. Source links, titles and license details accompany each display.

- [Criaud et al. © 2020, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7306625/#f0010), [Lam et al. © 2020, graphical abstract and Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7287276/), [Ju et al. © 2020, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7600704/#nutrients-12-03027-f002) and [Aster et al. © 2022, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9046584/#F3) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [Ellison-Wright et al. © 2008, licensee BioMed Central Ltd., Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2453122/#F1) under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).
