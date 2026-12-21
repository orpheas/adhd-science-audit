# What the imaging supplements show

**The shared controls warrant a correction to the participant count. The available evidence weakens the concern that these entries explain the right caudate finding.** A second review has two sample counts that conflict with primary abstracts, as well as an unresolved experiment count.

## McGrath and Stoodley

We matched 51 blocks containing 246 coordinates in Additional files 4–7 to the sample spreadsheet in Additional file 2 of the [ADHD and dyslexia review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/). [See the block-level comparison](ale_inputs.csv).

### Shared controls and the sensitivity analysis

File 7 contains separate entries for treated and never-medicated children from [Villemonteix](https://pubmed.ncbi.nlm.nih.gov/25934396/). Each has two coordinates. The primary study had 77 children including a single comparison group of 24. Summing both rows as if they were distinct people gives 101 entries. The authors’ spreadsheet marks **both entries excluded** from the analysis restricted to studies correcting for total brain volume.

The authors report that the same right caudate peak survived that restriction, with cluster size changing from 112 to 120 and the same reported ALE value (.00848). This is a broader restriction that drops other studies too. It supports persistence without those two entries, while leaving their individual effects on weighting unknown. The overlap appeared only under the more lenient input threshold in the main analysis.

### How many inputs were near the peak?

We measured Euclidean distance in millimeters from each block’s closest focus to the reported peak at MNI (10, 14, 8). Both nearest studies identified in the paper reproduce.

| Reduced gray matter file | Nearest study | Distance | Nearest other block |
|---|---|---:|---:|
| ADHD (7) | Yang | 2.24 mm | Brieber, 11.58 mm |
| Dyslexia (6) | Tamboer | 0 mm | Brown, 29.73 mm |

The two Villemonteix blocks were at least 34.6 mm away at displayed precision. Both Yang and Tamboer remained eligible for the brain-volume sensitivity analysis. [The follow-up analysis](CAUDATE.md) found that local overlap disappeared when either was dropped separately. Distance alone cannot determine statistical influence. The follow-up used independent NiMARE fits without reproducing the original corrected conjunction test.

### Sample sizes for spatial smoothing

In 48 of 51 blocks, the Subjects field equals the smaller of the two spreadsheet groups. This is an observed pattern, not a required convention. Iannaccone has 18 in both files versus 20 per group in the spreadsheet. Samea’s independent extraction lists 18 per group. Roman-Urrestarazu has 21 versus groups of 49 and 34. The [primary abstract](https://pubmed.ncbi.nlm.nih.gov/26307356/) identifies 21 ADHD participants in a separate functional MRI subset. Check the structural analysis denominator before interpreting this as an input error. Sample size affects the smoothing applied to coordinates.

## Samea et al.

We extracted all 98 modality rows in the [journal supplement, Table S2](https://ars.els-cdn.com/content/image/1-s2.0-S0149763418306626-mmc1.docx). References 34 and 43 appear under two modalities, leaving 96 distinct references. [See the row-level extraction](samea_s2.csv).

| Modality | Rows | Control greater | ADHD greater |
|---|---:|---:|---:|
| Resting fMRI | 6 | 5 | 6 |
| Task fMRI | 68 | 52 | 37 |
| Structural MRI | 24 | 23 | 6 |

A row can list both directions. The combined functional rows give 57 control-greater and 43 ADHD-greater labels. [Archived Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7966818/#T1) gives 57 and **1** experiments respectively. Its task-only ADHD-greater count is 38. The supplement counts rows, while one paper can supply multiple experiments. Neither 43 nor the previously inferred 41 is a verified replacement. The journal main text was inaccessible during this check, so a conversion error remains possible.

Two specific sample sizes need reconciliation.

- **Ercan, reference 27.** Table S2 gives 301 ADHD and 100 controls. The [primary abstract](https://pubmed.ncbi.nlm.nih.gov/26058607/) describes 301 people overall, including 101 + 50 + 50 = 201 ADHD participants and 100 controls. The number retained for each scan contrast may be smaller.
- **Yang, reference 106.** Table S2 gives 57 ADHD and 22 controls. The [primary abstract](https://pubmed.ncbi.nlm.nih.gov/19013775/) reports 57 in each group. The number 22 refers to girls in the ADHD group. McGrath and Stoodley also list 57 controls.

These discrepancies concern published sample descriptions. We cannot infer which values entered Samea’s analysis software or whether a corrected analysis would change the results. The main analysis reported no significant convergence.

## Reproduction

Run `python imaging_inputs.py` and `python -m unittest test_imaging_inputs` with the frozen CSVs. To regenerate, place the [McGrath supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/) and Samea DOCX at the paths in [the source hashes](imaging_inputs.sha256). Verify with `sha256sum -c imaging_inputs.sha256`, then use `python imaging_inputs.py --extract` with openpyxl and python-docx. We linked coordinate blocks by author and subgroup in file order. Spreadsheet row numbers are one-based.
