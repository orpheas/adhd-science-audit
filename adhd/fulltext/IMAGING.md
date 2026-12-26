# ADHD figure audit

[Trial registration · When did researchers choose the frontal measurement?](CHANNEL_REGISTRY.md)

[Four trials · Could one child account for the frontal result?](FRONTAL.md)

[Atomoxetine · Why did the parietal signal change more?](ATOMOXETINE.md)

[Oddball trials · Do the behavioral findings hold up?](ODDBALL.md)

[Three go/no-go trials · Did task performance change alongside the brain signal?](CROSSOVER.md)

[Medication review · Who served as controls across 23 studies?](MEDICATION_REVIEW.md)

[Optical imaging · Medication versus placebo, correlations and timing](FNIRS_THRESHOLDS.md)

[Task imaging · Treatment response, graph discrepancies and spectroscopy](TASK_IMAGING.md)

[Optical imaging · Subgroup labels, brain channels and retinal measurements](OPTICAL_CHECKS.md)

[PET and SPECT · Genetic associations and four reconstructed plots](MOLECULAR_IMAGING.md)

[Three MRI studies · Test independence and incremental value](MRI_VALIDATION.md)

[Four EEG studies · Test statistics and accuracy on new patients](EEG_VALIDATION.md)

[Six classifier studies · ADHD cases detected, label errors and uncertainty](DIAGNOSTIC_CHECKS.md)

[Peak statistics and published input counts](SDM_INPUTS.md) · [Coordinate space and source thresholds](SPACE_CHECK.md)

[How changing the coordinate list affected the ADHD map](CROSS_INPUTS.md)

[MRI figure and reported peak locations](ROMAN_FIGURE.md) · [Reuse in later reviews](ROMAN_REVIEWS.md)

[Published caudate coordinates compared with three atlases](ROMAN_ATLAS.md)

[All 23 reduced gray matter locations after individual study omissions](PEAK_OMISSIONS.md)

[Cluster sizes and comparison with all 23 published reduced gray matter peaks](CAUDATE_EXTENT.md)

[Right caudate overlap after 36 individual publication omissions](CAUDATE.md)

[Follow-up on analysis inputs, shared controls and journal supplements](IMAGING_INPUTS.md)

[Independent samples and shared controls in six imaging reviews](IMAGING_COUNTS.md)

[Second visual screen of 94 additional figures and two scatterplot reconstructions](FOLLOWUP_FIGURES.md)

[Five dopamine PET and reward fMRI reviews](REWARD.md)

[Seven task fMRI reviews on medication, attention and emotion](TASK_FMRI.md)

[Five resting-state fMRI studies and motion checks](RESTING.md)

[Four diffusion MRI studies, motion and multiple comparisons](DIFFUSION.md)

[Six structural MRI studies and long-term scan availability](STRUCTURAL.md)

[Seven ADHD-200 studies and the limits of diagnostic accuracy](ADHD200.md)

[Follow-up on model validation, participant counts and SPECT sample sizes](VALIDATION.md)
[Follow-up on 40 regional tests, related SPECT images and laboratory panels](SPECT.md)
**No convincing instance of misleading duplication emerged from 192 visually screened matches.** There is one credited reproduction across papers. Avoid counting it as independent evidence. The first pass covered six cross-paper and 20 within-paper matches. We screened the other 166 within-paper matches on contact sheets with feature boxes, then inspected selected panels at publication resolution. This is visual triage. No raw scans or uncropped laboratory data were authenticated.

## Material limitation in a SPECT study

[Amen, Henderson and Newberg (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8653781/) report **100% sensitivity and specificity** for their post-hoc regional analysis. The methods describe feature selection, logistic regression and ROC analysis of predicted probabilities. We found no description of held-out patients, cross-validation or external validation for this result. The authors explain that quantitative regional measures were independent of the original clinical diagnoses. That does not establish predictive performance in new patients. Comparing ADHD without comorbidities to healthy controls also leaves diagnostic discrimination in a mixed clinic population unresolved.

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8653781/#T1) compares 1,006 ADHD cases with 129 controls. The abstract describes unmatched controls, while the discussion calls them age-matched. The text reports age p ≤ .001 and a nonsignificant race comparison. The table gives .004 and <.001 respectively.

| Comparison | Printed summary | Table 1 | Ordinary unadjusted reconstruction |
|---|---|---|---|
| Age | 37.7 ± 15.5 vs 45.4 ± 16.9 | t = 2.9 | Absolute Welch t from 4.84 to 5.00 |
| Female | 34% vs 44% | p < .001 | p from .017 to .031 |
| Race, reported binary category | 31% vs 33% | p < .001 | p from .514 to .792 |

Run `python check_spect.py`. We assume independent groups, complete denominators, SDs and nearest printed rounding. We vary each mean and SD by half the last digit and enumerate compatible integer counts for uncorrected Pearson tests. These checks cannot reproduce adjusted or differently coded analyses. Rounding alone does not reconcile the table under these assumptions. The discrepancy warrants clarification and does not establish that the images were manipulated or the model results fabricated.

## Additional image checks

- **116** · Amen Figures 2 and 1 use similar grids. The axial and sagittal uptake patterns differ, including at the frontal arrows. The images illustrate two cases and cannot validate the classifier.
- **72** · [Rat histology, Fig. 6A](https://pmc.ncbi.nlm.nih.gov/articles/PMC11680085/#ijms-25-13652-f006). The reflected match spans two hemispheres in one section. Staining and boundaries differ. These halves are presented together as an anatomical reference.
- **157** · [Rat behavior and histology](https://pmc.ncbi.nlm.nih.gov/articles/PMC7026368/#F3). The boxes cover behavioral diagrams and plots above the tissue images in Figures 2 and 3. Paths differ visibly.
- **184** · [Mouse spinal cord, Fig. 3F](https://pmc.ncbi.nlm.nih.gov/articles/PMC11539593/#fig3). The match spans the c-Fos and p-CREB grids. We compared 50 × 51 pixel interiors of c-Fos with corresponding CREB and p-CREB fields in each genotype and row, separately in red and blue. Across 16 comparisons allowing ±5 horizontal and ±4 vertical pixels, peak normalized correlation remained below .27. This provides little support for a direct translated copy within those windows. Small crops, transformations and raw channel provenance remain unresolved. Run `python check_microscopy.py` with the cached JPEG and OpenCV.

## Review log

[All 192 visual classifications with figure links](imaging_review.csv) include the 26 initial assessments detailed below.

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

Additional unchanged CC BY 4.0 figures include [Amen, Henderson and Newberg © 2021, Figures 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8653781/) and [Bogdańska-Chomczyk et al. © 2024, Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11680085/#ijms-25-13652-f006).
