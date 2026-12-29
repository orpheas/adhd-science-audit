# Rank 6 · Resting-state brain activity in boys with ADHD

[Zang et al. (2007), pp. 83–91](https://helab.bnu.edu.cn/wp-content/uploads/pdf/Zang-Brain%20&%20Develop-2007.pdf) · [2012 erratum](https://doi.org/10.1016/j.braindev.2012.01.002) · [Verification script](zang_alff.py)

**The 11 plotted group differences agree in direction with the published table.** The locations came from an exploratory scan of the brain. We cannot establish which locations would survive a corrected analysis. PubMed and Europe PMC flag an erratum in volume 34, page 336. We matched that record in Crossref but could not obtain the notice text. This review applies to the 2007 PDF alone. Any interpretation of a reporting discrepancy awaits the correction text and independent verification.

## From images to test statistics

The authors retained the first 200 volumes for each of 28 participants and discarded two calibration volumes. Their motion screen removed two boys with ADHD and one control, leaving 13 and 12 respectively. They measured the amplitude of low-frequency fluctuations (ALFF) at 0.01–0.08 Hz relative to each participant’s brain-wide average. They applied 8 mm smoothing and tested group differences at each voxel.

Figure 3B shows means and standard deviations for the selected peaks. We extracted the original JPEG embedded in the PDF, located the red and blue error-bar caps and took the midpoint and half-height of each pair. The scale cancels in a pooled two-sample t statistic. A positive t means higher ALFF in controls. All 11 table statistics fall within the range obtained by shifting each of the four cap positions by one pixel in either direction. This tests digitization sensitivity only. It cannot verify the participants' measurements or provide independent replication.

| Peak | Region | Voxels | Table t | Plot t |
|---:|---|---:|---:|---:|
| 1 | Left cerebellum and fusiform | 85 | −3.687 | −3.671 |
| 2 | Right brainstem | 48 | −4.002 | −3.977 |
| 3 | Right inferior frontal | 45 | 3.823 | 3.781 |
| 4 | Right inferior temporal | 26 | −4.604 | −4.654 |
| 5 | Left sensorimotor | 25 | −3.197 | −3.196 |
| 6 | Left cerebellum | 24 | 3.362 | 3.461 |
| 7 | Right cerebellum | 22 | 3.789 | 3.816 |
| 8 | Right cerebellum | 20 | 3.828 | 3.832 |
| 9 | Right anterior cingulate | 18 | −3.836 | −3.867 |
| 10 | Left pons | 16 | −4.058 | −3.903 |
| 11 | Vermis | 14 | 3.397 | 3.566 |

## What survives a stricter threshold?

Each reported volume is an integer multiple of 27 mm³, the volume of a resampled voxel. Together they contain 343 voxels. All peak magnitudes exceed 2.807, the two-sided .01 critical t with 23 degrees of freedom. This says nothing about whether cluster boundaries would change.

The strongest peak gives p ≈ .000125. A Bonferroni test at .05 would retain it only in a family of at most 400 tests using the printed statistic. The search covered a brain mask, so counting only the 11 selected peaks would understate the number of tests. Bonferroni is conservative for nearby, correlated voxels. This sensitivity calculation cannot substitute for a permutation or cluster analysis with the original images. The authors explicitly describe the group analysis as uncorrected and discuss this limitation on page 89.

The 11 peaks also generate 44 correlations with motion and IQ. The highlighted pons association with IQ (r = .57, n = 13) would miss even .05/11 within the ADHD IQ column alone. Neither these correlations nor the group motion tests exclude confounding. The groups differed substantially in measured IQ.

## Secondary leads and detector ideas

Separate the within-group displays in Figure 2 from the between-group test in Figure 3. The authors explicitly varied the within-group display thresholds. Shared anatomy can reflect the normalization template. In Figure 3A we screened only colored overlays, splitting the montage into 29 fixed tiles. Twenty had at least ten qualifying pixels. No pair of those masks matched exactly at the original alignment or under horizontal reflection. This narrow test misses offsets, local edits, rescaling and compression differences. The published montage cannot establish the provenance of the scans.

## Reproduction

Run `python zang_alff.py rank6.pdf` with NumPy, SciPy, Pillow and PyMuPDF on the linked PDF. The script checks its SHA-256 before extraction. Run `python check_notice_links.py` for current linked records. No second model has independently confirmed any discrepancy.

```text
Active tiles and exact or reflected matches (20, [])
Voxels, printed t, pixel t, low corner, high corner, recalculated p
85 -3.687 -3.671 -3.793 -3.549 0.0012197
48 -4.002 -3.977 -4.204 -3.750 0.0005598
45 3.823 3.781 3.541 4.022 0.0008722
26 -4.604 -4.654 -5.054 -4.284 0.0001249
25 -3.197 -3.196 -3.280 -3.113 0.0040073
24 3.362 3.461 2.949 3.974 0.0026954
22 3.789 3.816 3.553 4.079 0.0009486
20 3.828 3.832 3.387 4.283 0.0008615
18 -3.836 -3.867 -4.149 -3.586 0.0008446
16 -4.058 -3.903 -4.215 -3.591 0.0004870
14 3.397 3.566 3.249 3.883 0.0024765
Voxels 343 maximum family at .05 400
Two-sided .01 critical t 2.8073356837699994
Pons IQ p 0.04196957274513974
```
