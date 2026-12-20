# Follow-up on ADHD SPECT and laboratory figures

## The regional statistics need clarification

[Amen, Henderson and Newberg, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8653781/#T3) reports 40 regional comparisons. **None of the 40 printed F statistics agrees with a conventional two-group one-way ANOVA using the published group sizes and treating ± as SD**, even allowing for rounding. The reconstructed F is larger in 39 rows and smaller for the right thalamus. The median ratio of reconstructed to reported F is 2.16. This systematic pattern merits checking the analysis specification before interpreting individual rows.

| Region | Printed F | Reconstructed F | Range from rounding |
|---|---:|---:|---:|
| Left caudate | 3.9 | 8.41 | 7.57–9.31 |
| Left cerebellum 7b | 33.2 | 70.77 | 68.07–73.55 |
| Right thalamus | 5.2 | 4.31 | 3.71–4.97 |

All 40 central reconstructions still pass a nominal .05 threshold. The discrepancies concern reproducibility and magnitude. They do not independently refute group differences, validate the separate classifier or show fabrication. The paper describes one-way ANOVA for group differences and covariates for logistic regression. **Actual per-region counts, the meaning of ±, model terms and degrees of freedom are needed.** Missing observations, different subsets or adjusted models could change the comparisons. The Table 3 footnote mentions baseline and concentration scans while the abstract specifies baseline only.

[All rows](spect_regions.csv) · [Calculation](spect_regions.py) · [Earlier demographic and accuracy review](IMAGING.md#material-limitation-in-a-spect-study)

We used 129 controls and 1,006 ADHD cases. Divide the squared mean difference by the pooled within-group variance times (1/129 + 1/1006). A separate check squared SciPy's equal-variance t statistic and reproduced all 40 point estimates. Each displayed value varies by half its last digit, including ±0.5 for whole numbers. The final CSV column uses F(1,1133) with the printed F, rounded to seven decimals. Values displayed as zero are below display precision. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8653781.1/Data_Sheet_1.PDF) is a STARD checklist. We found no participant data, independent validation set or alternative regional denominators in it.

## Which cohorts might overlap?

The 2021 ADHD study drew cases from Amen Clinics from April 1996 through November 2013. Its 129 healthy controls were recruited separately. Three publications describe healthy volunteers under Western IRB protocol 20021714.

| Source | Reported sample |
|---|---|
| [2011 BMI study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3125099/) | 36 selected from 97 healthy volunteers |
| [2015 PTSD and traumatic brain injury study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4488529/) | 116 healthy controls for the focused comparison |
| [2021 ADHD study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8653781/) | 129 healthy controls |

One protocol can cover multiple samples. The 2015 clinic sampling period also overlaps the ADHD period, but selection criteria differ. A participant crosswalk or aggregate overlap counts would be needed before assuming either independence or duplication. The [1997 pediatric study](https://pubmed.ncbi.nlm.nih.gov/9242893/) and [2008 older adult study](https://pubmed.ncbi.nlm.nih.gov/18720662/) describe 54 and 27 ADHD cases respectively. Their abstracts do not establish independent validation of the 2021 classifier.

## Repeated illustrations and one unresolved source question

We compared **49 figures across 11 papers**, including two ADHD figures already screened. The ten additional papers provide context about the same research group. They are not ten additional ADHD cohorts. The regional screen produced 27 distinct between-figure pairs, seven across publications. Neither of the two 2021 ADHD figures appeared in those seven pairs. This search cannot identify patients.

- Six pairs connect [2011 Figures 1, 2, 3, 5, 6 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3149839/) to [2021 Figures 4, 5, 7, 10 and the two halves of 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC8702964/). The images and teaching descriptions align. Count these as recurring illustrations.
- **Source clarification needed.** Compare the left columns of [2015 Figure 3, Healthy](https://pmc.ncbi.nlm.nih.gov/articles/PMC4488529/#pone.0129659.g003) and [2020 Figure 6, Normal BMI](https://pmc.ncbi.nlm.nih.gov/articles/PMC7683049/#jad-77-jad200655-g006). The 2020 text describes three different men of the same age while the caption uses the word “averaged.” Both views of the reference brain match closely. The surface also closely resembles the 2011 healthy illustration. A participant could meet both descriptions, or a reference rendering could illustrate both papers. The publications alone do not resolve whether this was an individual, an average or a reusable example. This observation does not establish that different patients were passed off using the same scan.

| 2015 healthy vs comparator | Surface detail | Active detail |
|---|---:|---:|
| 2020 normal BMI | .953 | .826 |
| 2020 overweight | .177 | .102 |
| 2020 obese | .208 | .074 |
| 2011 healthy illustration | .962 | .124 |

These are exploratory peak correlations after manually framing views, resizing to 140 × 160, subtracting a Gaussian blur (sigma 4), and searching ±5 pixels around alignment using the central 100 × 120 pixels. The two other BMI columns provide context. These values are neither identity probabilities nor formal significance tests. The 2011 active view does not show the same close match.

## Blots and microscopy

[Ju Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7600704/#nutrients-12-03027-f002), [Xu Figures 2, 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7026368/#F5) and [Kerosi Figures 1, 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11539593/#fig5) contributed 22 blot strips and 28 tissue fields. The 231 strip and 218 same-size tissue comparisons include reflections, 180° rotation and small shifts. Strip widths were normalized and each horizontal row centered. The strongest strip correlation (.865) involved two short two-lane actin controls in Kerosi Figures 1 and 3. Similar lane shapes are expected. The strongest tissue correlation (.584) was between two dentate gyrus views in Xu Figure 2. Neither result establishes copied data.

The [edge screen](lab_edges.csv) records the largest absolute median column step in each 11-pixel strip. The largest step (81 grayscale levels) is at x = 357 in Kerosi Figure 5F, near the end of the third c-Fos band. Lane edges and compression can cause abrupt changes. We could not determine splicing or control provenance from these small JPEGs. Full membranes and original microscopy channels would be needed.

## Reproduction and limits

Europe PMC query `AUTH:"Amen D" AND SPECT AND ADHD` returned 14 records. We used the 11 with PMC IDs and downloaded version 1 XML and figure assets. No linked correction or retraction appeared in the returned comment/correction fields for these 11. PubPeer could not be verified. No raw MRI, fMRI or SPECT data were reanalysed.

Run in adhd/fulltext with the existing imaging cache, SciPy, Pillow and the [original scan dependencies](IMAGING.md). Run spect_figures.py to build [sources](spect_sources.csv) and [directional hits](spect_hits.csv). Collapse reciprocal pairs and exclude within-paper pairs for the seven comparisons above. Run spect_panels.py for correlations and spect_regions.py for the table. Run lab_panels.py for [all laboratory pairs](lab_pairs.csv) and edges. Coordinates are zero-based. The follow-up is separate from the original 475-figure screen.
