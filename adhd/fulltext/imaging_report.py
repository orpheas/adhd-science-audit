"""Render reviewed matches from the frozen scan, without needing the PMC cache."""
import base64
import hashlib
from html import escape
from pathlib import Path
from report import read

credits = {
    'PMC8653781': ('Amen, Henderson and Newberg © 2021', '4.0'),
    'PMC11680085': ('Bogdańska-Chomczyk et al. © 2024', '4.0'),
    'PMC7306625': ('Criaud et al. © 2020', '4.0'),
    'PMC2453122': ('Ellison-Wright et al. © 2008, licensee BioMed Central Ltd.', '2.0'),
    'PMC7287276': ('Lam et al. © 2020', '4.0'),
    'PMC9046584': ('Aster et al. © 2022', '4.0'),
    'PMC7600704': ('Ju et al. © 2020', '4.0'),
}

cases = [
    (116, 'SPECT · Different uptake patterns, unresolved diagnostic accuracy', 'High',
     'The two grids share a layout. Frontal uptake differs in the sagittal slices. These are individual examples. The authors report 100% sensitivity and specificity for a post-hoc regional analysis of 1,006 ADHD cases and 129 healthy controls. No independent test sample is described. Table 1 also conflicts with the text on age and race. The paper does not establish perfect accuracy in new patients.',
     ['Fig. 2 · ADHD', 'Fig. 1 · Healthy control']),
    (72, 'Rat brain · Two hemispheres in a single section', 'High',
     'The mirror match falls on opposite sides of the same anatomical reference. The edges and staining differ. The authors use this section to show where they measured the striatum. Both boxes refer to panel A.',
     ['Fig. 6A · Left of image', 'Fig. 6A · Right of image']),
    (15, 'Brain maps · Similar anatomy, different findings', 'Moderate',
     'The grayscale anatomy aligns after a horizontal flip at z = 10. Ellison-Wright explicitly describes a template. The red regions differ. Criaud reports left-sided activation (Table 4, peak x = −29 at z = 10), consistent with the L label. Ellison-Wright reports right-sided gray matter reduction. A shared display template is plausible. The images alone cannot establish its origin.',
     ['Fig. 2 · Middle slice, fMRI', 'Fig. 1 · Gray matter meta-analysis']),
    (4, 'Cortical thickness · The review credits the original map', 'High',
     'The maps in panel B compare 17 persistent ADHD cases with 57 controls. The review adds an arrow and explicitly credits reproduction with permission in its caption. Count this as one result when weighing the evidence.',
     ['Proal et al. · Fig. 1B', 'Castellanos et al. · Fig. 2']),
    (5, 'fMRI · One result appears twice in the same paper', 'High',
     'The graphical abstract repeats a map from the main figure to summarize the finding. Both displays belong to the same analysis.',
     ['Graphical abstract', 'Fig. 1']),
    (52, 'SPECT · The matcher picked up the medication labels', 'High',
     'The boxes cover the shared “-MPH” lettering. The caption describes one person scanned seven days apart. This match gives no information about whether the scans are independent acquisitions.',
     ['Fig. 3 · Off medication', 'Fig. 3 · On medication']),
    (146, 'Protein blots · Similar layout, different bands', 'Moderate',
     'The boxes span both blots and charts. The panels share condition labels and axes. DAT and DRD2 bands differ in shape and intensity. The published image is too small to resolve the provenance of the β-actin controls. Original uncropped blots would be needed.',
     ['Fig. 2B · DAT', 'Fig. 2C · DRD2']),
]

def panel(row, box, label):
    pmc = row['pmc']
    url = f'https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/#{row["figure"]}'
    title = escape(row['title'])
    if pmc not in credits:
        return f'<p><a href="{url}">{label}</a><br>{title}</p>'
    author, version = credits[pmc]
    data = (Path('comparisons') / row['file']).read_bytes()
    assert hashlib.sha256(data).hexdigest() == row['sha256']
    encoded = base64.b64encode(data).decode()
    x,y,u,v = [100*float(n) for n in box.split()]
    style = f'left:{x:.2f}%;top:{y:.2f}%;width:{u-x:.2f}%;height:{v-y:.2f}%'
    return f"""<figure><strong>{label}</strong>
    <a class="frame" href="{url}"><img alt="{author}, {label}" src="data:image/jpeg;base64,{encoded}">
    <span class="mark" style="{style}"></span></a>
    <figcaption>{author} · <a href="https://creativecommons.org/licenses/by/{version}/">CC BY {version}</a>
    <br><a href="{url}">{title}</a></figcaption></figure>"""

def render_images():
    rows = [r for r in read('imaging_sources') if r['sha256']]
    hits = read('imaging_hits')
    assert (len(rows), len(set(r['pmc'] for r in rows)), len(hits)) == (475,138,192)
    assert [i for i,h in enumerate(hits) if rows[int(h['left'])]['pmc'] != rows[int(h['right'])]['pmc']] == [4,15,58,156,174,188]
    out = ["""<h2>Image forensics</h2>
    <p><strong>No convincing evidence of misleading duplication in 245 visually screened matches.</strong>
    One map appears in two papers with explicit credit. Counting it twice would overstate the evidence.</p>
    <p>569 figures from 162 papers · 8 matches between papers and 237 within papers.
    These include charts and diagrams. Published figures cannot authenticate raw scans or rule out manipulation.</p>
    <details><summary>94 additional figures · What matched across papers?</summary>
    <p>Of 53 new candidates, two matched the anatomy of a brain slice labeled 10 across papers. The colored results differed in location and shape. The other 51 matches were within papers.</p>
    <p>We also read 25 points from each of two Fassbender scatterplots. All four published correlations we checked were within .01 of our estimates. The separate behavioral table discrepancies remain unresolved.</p>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/FOLLOWUP_FIGURES.md">Review the matches and scatterplot calculations</a></p></details>
    <h3>Was the frontal measurement chosen before enrollment?</h3>
    <p><strong>WHO lists all four positive methylphenidate and atomoxetine studies as retrospectively registered.</strong> Their primary outcomes name frontal activation. None names right channel 10. UMIN lists public disclosure 36 to 91 days after the stated start dates.</p>
    <details><summary>What does this change?</summary>
    <p>The frontal differences hold up statistically with the channel fixed. The records cannot establish that researchers chose the exact channel before seeing data. In the methylphenidate oddball study, the researchers considered treated children’s signals when selecting it. The atomoxetine go/no-go registry also specifies a four-day washout, while the paper says two days.</p>
    <p>A separate, prospectively registered guanfacine study names channel 10 and found no significant effect there. It tested a different medication and analyzed only 11 children for that outcome.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CHANNEL_REGISTRY.md">Compare the five registry records with the papers</a></p>
    <h3>Could one child account for the frontal result?</h3>
    <p><strong>All four frontal comparisons would still pass the .05 threshold after removing any one child.</strong> In two studies each of methylphenidate and atomoxetine, the frontal signal was higher after medication than after placebo. The plots and tables agree on the direction in all four studies.</p>
    <details><summary>How does the parietal finding compare?</summary>
    <p>The frontal differences after dosing ranged from .049 to .090 mM·mm. The atomoxetine parietal difference was .002. Only the parietal result could cross the .05 threshold after removing one child. We cannot tell whether any actual child would change it.</p>
    <p>These bounds assume the reported paired tests and keep the selected channels fixed. They concern brain oxygenation during a task. They cannot establish symptom relief or authenticate the recordings.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/FRONTAL.md">Compare 16 plotted traces and check the statistical bounds</a></p>
    <h3>Why was the change larger on atomoxetine?</h3>
    <p><strong>The parietal signal started lower on the medication day and ended almost level with placebo.</strong> In 15 children, right channel 22 averaged .050 after atomoxetine and .048 after placebo. The difference in changes was .048, of which .046 came from the gap before dosing.</p>
    <details><summary>What do the figures and appendix show?</summary>
    <p>The red traces in Figure 3 support this pattern. The reported p = .028 tests the difference in changes. The two post-dose means alone could not give a significant paired result with the published variability. A separate frontal signal showed a larger post-dose gap.</p>
    <p>The appendix describes two mean and SD pairs as healthy controls. Both match treated children in Table 4. The actual control values support the two regions selected in the main analysis.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ATOMOXETINE.md">Check the waveforms and the pre-dose arithmetic</a></p>
    <h3>Do the oddball trials show better attention?</h3>
    <p><strong>Two reported behavioral effects depend on which cutoff the authors intended.</strong> In the methylphenidate trial, response-time variability (p = .037) and wrong-button errors (p = .042) pass the table’s .05 cutoff. Both miss the .025 cutoff in the methods. The atomoxetine trial found no significant difference on any of three task measures.</p>
    <details><summary>Why do the response counts need checking?</summary>
    <p>Correct, incorrect and missed responses should account for all trials. In one control condition they total 102.9%. Six of eight published sums exceed what rounding could explain under the paper’s definitions.</p>
    <p>Both drugs changed a frontal oxygenation signal relative to placebo. Across four trials, the estimates were too imprecise to establish a return to within half a control standard deviation of the healthy group mean. That margin is an illustration, not a clinical cutoff.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ODDBALL.md">Check the rate totals, statistical cutoffs and four-trial comparison</a></p>
    <h3>Did children perform better when the brain signal changed?</h3>
    <p><strong>Two drugs changed a frontal signal relative to placebo. None of nine task comparisons reached statistical significance.</strong> Three small trials measured accuracy when children had to respond or hold back, plus reaction time. These tasks cannot establish whether everyday symptoms improved.</p>
    <details><summary>Which imaging results held up?</summary>
    <p>Methylphenidate (p = .002) and atomoxetine (p = .018) changed oxygenated hemoglobin at right channel 10. Guanfacine XR showed no clear effect there (p = .923). Its highlighted channel 18 result failed correction for multiple tests.</p>
    <p>Five of 12 atomoxetine comparisons with healthy controls could not be reproduced from the summaries under an independent test. Those comparisons are separate from the within-child placebo result.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CROSSOVER.md">See the three trials, confidence intervals and table discrepancies</a></p>
    <h3>Who served as controls in the medication review?</h3>
    <p><strong>The review counted 32 healthy controls as children with ADHD.</strong> Poliakova classified two groups of 16 as medication-naïve children with ADHD. Both original reports describe healthy controls. Reclassifying those groups changes the ADHD count from 468 to 436 across 645 study entries.</p>
    <details><summary>What does that change?</summary>
    <p>Neither group provides a separate comparison with medication-naïve children who have ADHD. The original drug and placebo comparisons within the same children remain intact. Three citation labels also lead to the wrong study unless matched by medication, task and group size.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/MEDICATION_REVIEW.md">Check the 23 study rows and original comparator descriptions</a></p>
    <h3>Did methylphenidate change the response to angry faces?</h3>
    <p><strong>Kobayashi’s direct comparison with placebo narrowly misses the study’s cutoff.</strong> The left occipital response after medication differs from baseline (adjusted p = .04837). Comparing the change on medication with the change on placebo gives .05076. Both raw probabilities round to .004.</p>
    <details><summary>How much does rounding matter?</summary>
    <p>The direct comparison stays above .05 across the full rounding range (.05019–.05135). Five of 17 results marked significant miss the stated cutoff throughout their rounding ranges. This finding concerns brain activity during a task. It does not measure symptom relief.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/FNIRS_THRESHOLDS.md">Check the 17 results and two related connectivity studies</a></p>
    <h3>Did genotype predict a different response to treatment?</h3>
    <p><strong>Li’s two groups showed similar changes in brain oxygenation.</strong> After four weeks of methylphenidate, only the larger group reached statistical significance. The separate tests leave the difference between groups unresolved.</p>
    <details><summary>What changed after checking the graphs and statistics in two other studies?</summary>
    <p>Zhu’s graph suggests decimal errors in three channels. Using the graph instead of the printed summaries makes all six reported channel differences plausible. Hai’s spectroscopy study found no significant group differences with either one-sided or two-sided tests.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TASK_IMAGING.md">Review the treatment contrasts, graph measurements and spectroscopy tests</a></p>
    <h3>Which children showed the brain activity differences?</h3>
    <p><strong>Liao’s Results paragraph names the wrong subgroup according to Figure 3 and the supplement.</strong> The seven highlighted channels compare children with ADHD and learning disabilities with children who have ADHD alone. The paragraph names oppositional defiant disorder. That comparison has no significant channels.</p>
    <details><summary>How did the other optical imaging findings hold up?</summary>
    <p>In Kaymak’s study, three retinal sectors survived correction across 14 comparisons. Neither whole-eye average survived that check, although both passed when considered as a pair. Cui reported corrected activation findings and exploratory connectivity results.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/OPTICAL_CHECKS.md">Review the six panels, channel tests and retinal comparisons</a></p>
    <h3>Do the PET and SPECT results hold up?</h3>
    <p><strong>Two genetic comparisons in Kautzky’s PET study point in the opposite direction from the discussion.</strong> The printed counts and allele coding imply fewer copies of one variant and more of the other in ADHD. One PET interaction misses the study’s corrected threshold (p = .0051 versus .001). Another depends on which of two conflicting statistics is correct.</p>
    <p>In Aster’s SPECT study, all four correlations matched the plots within .01. The right caudate symptom result held up after removing each point in turn. The striatal symptom result depended more on one observation.</p>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/MOLECULAR_IMAGING.md">Check the allele counts, PET tests and SPECT plots</a></p>
    <h3>Does adding MRI help identify ADHD?</h3>
    <p><strong>Hsieh’s 83.24% accuracy may include information from the test children.</strong> The workflow shows brain regions chosen before the test split. Each child contributed to 148 of 149 group comparisons. Reusing the combined map would compromise the independent test.</p>
    <details><summary>What did two studies find when they added MRI?</summary>
    <p>Zhou’s three-scan model ranked cases better, but detected 60.90% of ADHD cases versus 62.99% using two scans. A separate supplement table repeats 15 structural MRI comparisons and omits the diffusion-only tests.</p>
    <p>Öztekin’s model with ratings, demographics, cognitive tasks and MRI gained 1.8 percentage points over ratings alone. The comparison cannot isolate MRI’s contribution.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/MRI_VALIDATION.md">Review the MRI workflow, workbook rows and accuracy calculations</a></p>
    <h3>How well does EEG classification work for a new person?</h3>
    <p><strong>In Barua’s study, errors rose from 185 to 921 on the same 4,173 signals.</strong> Accuracy fell from 95.57% to 77.93% when each person was held out. All 14 channels and 12 voting results showed the same direction.</p>
    <p><strong>Two statistical comparisons need verification.</strong> Dubreuil-Vall’s networks scored 88%, 86% and 78%. Ordinary tests on the described two-person folds cannot yield the reported test statistics. The ranking stands, but the evidence for superiority is unclear.</p>
    <details><summary>What do the two child studies show?</summary>
    <p>Attallah’s 99.1% counts 8,158 segments from 121 children. It leaves accuracy for a new child open. Sanchis explicitly separated children across sets. The 14-channel model led on accuracy and the 11-channel model on recall. The different methods prevent a direct comparison between papers.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/EEG_VALIDATION.md">Check the test limits and seven EEG confusion matrices</a></p>
    <h3>How many ADHD cases did the models miss?</h3>
    <p><strong>Two MRI models missed more than half of the ADHD cases.</strong> Their overall accuracy includes correct decisions about controls. Both used ADHD-200 data, so the results overlap.</p>
    <ul><li>Dey · 69.6% overall accuracy, 38 of 78 ADHD cases detected</li><li>Sen · 67.3% overall accuracy, 35 of 77 ADHD cases detected</li></ul>
    <details><summary>Four more studies · What held up?</summary>
    <p>Lim’s Results support 75.9% ADHD sensitivity against healthy controls. The discussion gives 81.5%, which matches the positive predictive value. Tan’s 19 accuracy rows passed the rounding check.</p>
    <p>Wiebe’s selected model identified 14 of 18 ADHD participants. The 95% Wilson interval for sensitivity spans 55–91%. Luo’s wearable outperformed the rating scale on sensitivity and specificity under every pairing compatible with the table, despite label and count discrepancies.</p>
    </details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/DIAGNOSTIC_CHECKS.md">See the six studies and reconstructed counts</a></p>
    <h3>Do the review’s numbers measure peak effects?</h3>
    <p><strong>Six values in Liloia’s review closely match conversions of probabilities for whole brain regions.</strong> Those probabilities alone cannot tell us the size of the effect at a single point. The impact on the review’s conclusions is unknown.</p>
    <details><summary>Check 19 values and 42 experiment counts</summary>
    <p>All six Lim values are within .006 of our conversions. Another 13 entries from Tamboer and Roman-Urrestarazu have the same magnitude, 1.66, consistent with converting a .05 cutoff. We cannot confirm how the authors calculated each value.</p>
    <p>The article counts 149 ADHD locations. The methods table and download contain 152. For dyslexia, the article and download give 97 while the table totals 98.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/SDM_INPUTS.md">See the source tables and calculations</a></details>
    <details><summary>What changed when we checked coordinate systems?</summary>
    <p>Lim’s table labels six coordinates as Talairach. The earlier review lists the same numbers in an MNI file. Converting those six changed the number of qualifying ADHD clusters from six to seven. Keeping only Lim’s two corrected locations gave eight. The shared caudate result held steady.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/SPACE_CHECK.md">Compare the coordinate and threshold checks</a></details>
    <h3>One extra coordinate changed the ADHD map</h3>
    <p><strong>A 44-voxel cluster appeared when we added one location from the later review.</strong> Removing the study with a nearby point erased that cluster. The shared right caudate result stayed the same.</p>
    <details><summary>Compare 246 earlier and 249 later coordinates</summary>
    <p>Of 246 earlier locations, 203 had identical numbers and 40 matched after conversion between coordinate systems. Three differed and the later list added three. Eighteen identical triples need a check on which coordinate system was used.</p>
    <p>The extra Sasayama point was 2 mm from a Moreno-Alcázar point. The new cluster met our uncorrected p &lt; .001 and size rules. We kept the analysis method fixed. The original studies may have used different adjustments.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CROSS_INPUTS.md">See the coordinate differences and seven map comparisons</a></details>
    <h3>Two published caudate coordinates need verification</h3>
    <p><strong>Three atlases place both points outside the caudate.</strong> Roman-Urrestarazu and colleagues described two MRI findings as caudate changes. The nearest atlas caudate was at least 14 mm from the left point and 20 mm from the right.</p>
    <p><strong>The figure also raises a question.</strong> The reported peaks appear about 14–16 mm and 24–26 mm from the nearest blue areas in the corresponding slices of Figure 1.</p>
    <details><summary>How reliable are the distances?</summary>
    <p>We aligned the grayscale anatomy to reference slices and repeated the measurements with two versions of the figure, two template resolutions and three color thresholds. These estimates depend on the caption and alignment. The original maps would help distinguish a reporting error from a display issue.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ROMAN_FIGURE.md">Check the figure measurements</a></details>
    <details><summary>Which reviews reused the coordinates?</summary>
    <p>McGrath and Stoodley and a second team led by Liloia included both points in their published inputs. Liloia’s analysis found no significant dyslexia effect, preventing a comparison of the two conditions.</p>
    <p>Two more reviews list 65% male participants in the ADHD group and 57% in controls. The original structural study gives 76% and 50%. Across both reviews, four of 222 numeric percentages could not be obtained by rounding whole-person counts.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ROMAN_REVIEWS.md">Check the later reviews and group counts</a></details>
    <details><summary>Why this matters for the later ADHD review</summary>
    <p>McGrath and Stoodley’s review copied the coordinates accurately. It labeled a nearby result as right cingulate. Removing this paper left the nearest qualifying cluster 30 mm from that result. Original maps would help resolve the discrepancy.</p>
    <p>This concerns a different location from the ADHD–dyslexia overlap. All three atlases place that overlap in the right caudate.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ROMAN_ATLAS.md">Compare the atlas labels and sample sizes</a></details>
    <h3>How stable were the 23 reported locations?</h3>
    <p>Our initial maps matched 11 of 12 dyslexia locations and 6 of 11 ADHD locations. Removing Tamboer lost six dyslexia matches and added one. No single ADHD paper removal lost more than two matches.</p>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/PEAK_OMISSIONS.md">See which papers affected each location</a></p>
    <h3>Right caudate · Does the overlap depend on individual papers?</h3>
    <p><strong>Removing either Yang or Tamboer eliminated local overlap in our reanalysis.</strong> The planned cutoff left one isolated voxel. Only the relaxed cutoff produced a qualifying cluster of 14 voxels, retained in the other 34 omissions. McGrath and Stoodley described the original ADHD and dyslexia finding as exploratory.</p>
    <p><strong>Even removing one coordinate was enough.</strong> The dyslexia coordinate at the shared location came from a group difference that failed correction for multiple comparisons.</p>
    <details><summary>What did the original studies show?</summary>
    <p>Keeping all studies but dropping either the Tamboer coordinate or the closest Yang coordinate reduced nearby overlap from 14 voxels to zero. The review allowed different statistical thresholds across studies.</p>
    <p>All 11 Tamboer coordinates matched Table 2. The significant correlation cited by the review concerned behavior within the dyslexia group. It cannot establish a difference between groups.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CAUDATE_FOCUS.md">Check the source table and single-coordinate tests</a></details>
    <details><summary>How closely did the maps match 23 published peaks?</summary>
    <p>At p &lt; .001, 22 of 23 peaks were within 2 mm of a voxel that passed in the corresponding map. Requiring a connected region of at least seven voxels left 17 of 23. Five regions were smaller and one peak lay outside our brain mask.</p>
    <p>We interpreted the paper’s minimum size of 50 as mm³ based on its tables. Our overlap counts use uncorrected maps. They cannot establish corrected significance or authenticate scans.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CAUDATE_EXTENT.md">See the cluster checks and all peak comparisons</a></details>
    <details><summary>Compare the 40 map fits · 14 nearby voxels fell to zero</summary>
    <p>We counted locations within 10 mm of the reported peak that met the uncorrected p &lt; .005 cutoff in both maps.</p>
    <ul><li>All studies · 14 voxels</li><li>Without Yang’s ADHD paper · 0</li><li>Without Tamboer’s dyslexia paper · 0</li><li>Without both comparisons sharing controls · 14</li><li>Brain-volume-adjusted subset · 14</li></ul>
    <p>This measures sensitivity to individual publications. We did not reproduce the authors’ corrected conjunction test. <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CAUDATE.md">Read the methods and download the results</a></p></details>
    <details><summary>Journal supplements · 51 coordinate blocks and 98 imaging rows checked</summary>
    <p>Two sample counts in Samea’s supplement conflict with primary reports. Ercan’s 301 participants include 100 controls. Yang reports 57 controls where the supplement lists 22. We could not verify which numbers entered the software.</p>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/IMAGING_INPUTS.md">See the source comparisons and right caudate calculations</a></p></details>
    <h3>Six imaging reviews · How many independent samples?</h3>
    <p><strong>One review counts the same 24 controls twice in its total.</strong> The authors report that the same right caudate peak remained after excluding both comparisons in a sensitivity analysis.</p>
    <details><summary>McGrath and Stoodley · The reported 763 controls include at least 24 repeat entries.</summary><p>At most 739 controls were distinct. The authors report that the right caudate peak persisted in a narrower analysis excluding both comparisons that shared controls. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6873566/#Tab1">Read the paper</a></p></details>
    <details><summary>Ellison-Wright · Four primary papers also appear in a later structural MRI review.</summary><p>The seven comparisons from six papers reconcile. Shared papers account for 173 of 257 entries here. Agreement with McGrath and Stoodley draws partly on the same evidence. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2453122/#T1">Read the paper</a></p></details>
    <details><summary>Rubia · The 212 entries come from 14 datasets across 10 references.</summary><p>Four papers contribute two contrasts each. Counting one per paper gives 153 entries, with further overlap possible. The authors report similar findings after accounting for overlap. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4183380/#t0020">Read the paper</a></p></details>
    <details><summary>Cortese · The 55 papers give an approximate participant count.</summary><p>The authors removed complete overlap and reported 741 ADHD and 801 comparison participants. They acknowledge partial overlap remains possible. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3879048/#T1">Read the paper</a></p></details>
    <details><summary>Noordermeer · Four of five reports used largely overlapping samples.</summary><p>The authors appropriately withheld a pooled estimate for these executive tasks in conduct and oppositional disorders. ADHD was a comparison or co-occurring condition. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4762933/#Tab3">Read the paper</a></p></details>
    <details><summary>Samea · One table lists a single experiment despite a stated minimum of 17.</summary><p>The journal supplement lists 43 functional MRI rows in that direction. Rows and experiments can differ. Two sample sizes also conflict with primary reports. The main analysis found no consistent regional pattern. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7966818/#T1">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/IMAGING_COUNTS.md">See the six reviews and 103 source entries</a></p>
    <h3>Five reward imaging studies · Dopamine PET and fMRI</h3><p>Only one of three regions in a PET study showed a significant change over time. The other two differed between groups at follow-up.</p>
    <details><summary>Wang · Only one of three regions showed a significant change over time.</summary><p>The abstract lists all three beside a 24% increase. Only ventral striatum changed significantly within ADHD. Caudate and putamen differed between groups at follow-up. The percentage uncertainty needs clarification. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3655054/#pone-0063023-t003">Read the paper</a></p></details>
    <details><summary>Furukawa · The right ventral interaction gives p = .086 despite a bilateral claim.</summary><p>The table marks it as a trend. Left ventral and left dorsal interactions pass .05. This concerns the difference between reward anticipation and delivery. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3935853/#pone-0089129-t002">Read the paper</a></p></details>
    <details><summary>Volkow · Treatment · The dopamine association appeared after treatment.</summary><p>The inattention correlation of .70 gives p ≈ .00059 in 20 adults. A baseline challenge did not establish a pretreatment predictor. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3350870/">Read the paper</a></p></details>
    <details><summary>Volkow · Motivation · A motivation correlation gives p ≈ .012 versus the printed &lt;.01.</summary><p>For 86 participants, r = .27 still passes the prespecified .05 level. The midbrain result also holds up. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3010326/#T3">Read the paper</a></p></details>
    <details><summary>Plichta and Scheres · Both reward meta-analysis Z tests reproduce.</summary><p>The overall standardized difference of .48 gives an approximate 95% interval of .24 to .72. The narrower task selection overlaps the full set. We did not refit the meta-analysis. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3989497/">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/REWARD.md">Read the 5 reviews and calculations</a></p>
    <h3>Seven task fMRI studies · Medication and behavior</h3><p>Changes in symptoms, task performance and brain activity can differ. These checks cover published results without reprocessing scans.</p>
    <details><summary>Posner · Direct medication comparisons found no significant change.</summary><p>A separate post hoc test supported normalization at p = .04. The direct on/off comparisons for amygdala activity and connectivity were inconclusive. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3155780/">Read the paper</a></p></details>
    <details><summary>Liddle · The medication, diagnosis and motivation interaction reproduces.</summary><p>F(1,17) = 8.904 gives p = .0083. The study retained 18 matched pairs and included known responders in an unblinded design. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4754961/">Read the paper</a></p></details>
    <details><summary>Peterson · Symptoms improved, while the Stroop change remained uncertain.</summary><p>In 16 known responders, mean interference fell from 143.7 to 129.0 with reported p = .27. Three demographic statistics labeled t appear to use F tests. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3289412/#T2">Read the paper</a></p></details>
    <details><summary>Rubia · Positive correlations below .40 conflict with the stated p &lt; .05.</summary><p>With 12 boys a two-sided Pearson test requires a magnitude above .576. Verify the inequality for the placebo group. This leaves the separate medication contrast open. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3139835/">Read the paper</a></p></details>
    <details><summary>Fassbender · Identical reaction time means conflict with a reported t of .73.</summary><p>Omission tests also disagree with the SD labels. The matching-task result crosses .05 under a literal reading. Check whether the table uses standard errors. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4721585/#T2">Read the paper</a></p></details>
    <details><summary>Brotman · The overall amygdala test gives p = .0048 versus &gt;.01 printed.</summary><p>The four-group result is stronger than printed. The ADHD versus control follow-up was reported at .05 and is sensitive to multiple comparisons. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3075433/">Read the paper</a></p></details>
    <details><summary>Suskauer · The prefrontal follow-up used a five-voxel threshold.</summary><p>The usual whole-brain procedure required 72 voxels. Four whole-brain correlation significance labels agree with nominal calculations. The exploratory follow-up used a more permissive threshold. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3932630/#T2">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TASK_FMRI.md">Read the 7 reviews and calculations</a></p>
    <h3>Five resting-state fMRI studies · What survived correction?</h3>
    <p><strong>One network diagram shows only uncorrected connections.</strong> A separate classifier result conflicts with its reported sensitivity and specificity. We checked published summaries without reprocessing scans.</p>
    <details><summary>Fair · Default network · No Figure 2 connection survived correction for multiple comparisons.</summary><p>The authors clearly label these results as exploratory in the text. Twelve regions allow 66 pairs. The separate Figure 1 voxel analysis passed correction. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2997893/">Read the paper</a></p></details>
    <details><summary>Fair · ADHD subtypes · One classifier reports 77.0% accuracy where the rates imply 76.0%.</summary><p>For the combined subtype under procedure 5, sensitivity and specificity imply 79 correct out of 104. Check the averaging rule. The other five comparisons differ by less than 0.062 percentage points. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3563110/#T3">Read the paper</a></p></details>
    <details><summary>Hulvershorn · Subgroup counts leave 25 outside the analysis, yet the text says 26 excluded.</summary><p>The primary motion exclusions reconcile. Separately, the sex comparison gives p = .378 versus .038 printed. The recalculation supports the authors’ description of no significant sex difference. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3961844/#T1">Read the paper</a></p></details>
    <details><summary>Tomasi and Volkow · All 551 participants in the final analysis are accounted for.</summary><p>Eight ADHD participants were excluded for motion and twelve controls for medication information or use. Boys made up 80% versus 53%. The model adjusted for gender, age and movement. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3479644/#T1">Read the paper</a></p></details>
    <details><summary>Kucyi · Head motion gives p ≈ .22 versus .25, with no change at .05.</summary><p>Both standard independent tests give about .22. The authors report a .99 correlation between brain maps with and without motion adjustment. We did not reproduce those maps. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4562390/#T1">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/RESTING.md">See the five resting-state reviews and calculations</a></p>
    <h3>Four diffusion MRI studies · Which white matter findings hold up?</h3>
    <p><strong>Hamilton’s two findings fall below .05 individually, but neither survives correction across nine tracts.</strong> In Onnink, both highlighted cognitive associations survive correction across 44 tests. We checked published statistics and motion methods.</p>
    <details><summary>Hamilton · Neither highlighted tract survives correction across nine comparisons.</summary><p>The authors tested each tract at .05. Both findings (.017 and .020) drop out under our Bonferroni and Benjamini–Hochberg checks. Treat them as exploratory. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2819371/#T2">Read the paper</a></p></details>
    <details><summary>Lawrence · One of three sibling findings meets the stricter primary threshold.</summary><p>The authors used .05 for sibling follow-ups. Only the anterior thalamic radiation clears .006 in siblings. One other comparison moved from .04 to .07 after five exclusions. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3633105/#T2">Read the paper</a></p></details>
    <details><summary>Onnink · Two pooled associations survive correction across 44 tests.</summary><p>Our approximate comparisons between ADHD and control correlations gave p = .442 and .085. The evidence does not establish that either association differs by diagnosis. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4515357/#T3">Read the paper</a></p></details>
    <details><summary>Nagel · The motion test leaves room for substantial differences.</summary><p>After two exclusions per group, p ≈ .19 reproduces. The estimated 95% interval spans −1.12 to 0.22 standard deviations. This leaves uncertainty about motion in the remaining 36 children. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3150529/">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/DIFFUSION.md">See the four diffusion reviews and calculations</a></p>
    <h3>Six structural MRI studies · What changed on recalculation?</h3>
    <p><strong>Two reports give stronger statistical evidence than we could reproduce.</strong> The selected brain differences still meet .05. Two long-term studies share one cohort. These checks cover published text and tables.</p>
    <details><summary>Batty · Frontal gray matter gives p ≈ .013, ten times the printed .0013.</summary><p>F(1,47) = 6.67 still meets .05 after brain volume adjustment. It narrowly misses .0125 in our illustrative four-lobe correction. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2829134/">Read the paper</a></p></details>
    <details><summary>Narr · Two thinning results remain below .05. A fluid result conflicts.</summary><p>Global thickness gives p = .0204 and .0148, above the reported bounds. For cerebrospinal fluid, F(1,43) = 41 conflicts with p = .84. A missing decimal could explain it. Verify the original output. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2891193/">Read the paper</a></p></details>
    <details><summary>Proal · Usable scans covered 29% of the ADHD group and 45% of comparisons.</summary><p>The 33-year follow-up retained 59 of 207 and 80 of 178 for MRI. Unequal availability limits generalization. Cortese used the same original cohort. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3554238/#T1">Read the paper</a></p></details>
    <details><summary>Cortese · Diffusion scans covered 25% of the ADHD group and 37% of comparisons.</summary><p>Usable data remained for 51 of 207 and 66 of 178. The gap includes losses before scanning. This study shares the original cohort with Proal. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3720804/#T1">Read the paper</a></p></details>
    <details><summary>Shaw · Surface area · All ten baseline differences hold up at .01 despite two small discrepancies.</summary><p>Right frontal and occipital t values give 3.98 and 2.96 versus 4.1 and 2.9. The 837 scans came from 465 children. We did not refit the developmental curves. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10376909/#T2">Read the paper</a></p></details>
    <details><summary>Shaw · Adult outcomes · Men made up 67% of the remitted group and 43% of the persistent group.</summary><p>The sex imbalance holds under both Fisher and Pearson tests. The authors examined sex interactions. These counts cannot establish what explains the cortical trajectories. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5922431/#T1">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/STRUCTURAL.md">See the six reviews and calculations</a></p>
    <h3>Seven ADHD-200 studies · Who did the models miss?</h3>
    <p><strong>At two sites, a classifier missed every ADHD case despite accuracy above 70%.</strong> These papers share a benchmark and may reuse participants. We checked published results and methods. These checks cannot authenticate scans.</p>
    <details><summary>Colby · The classifier missed every ADHD case at two sites.</summary><p>Combined three-class accuracy reached 73% at KKI and 76% at OHSU. Binary sensitivity was zero at both sites and 24% overall in Table 4. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3419970/#T4">Read the paper</a></p></details>
    <details><summary>Dai · One row cannot fit the 169-person test set.</summary><p>ReHo accuracy implies 96 correct overall, yet its specificity requires at least 121 correct controls under simple pooled counting. Check averaging and exclusions. The combined model fits and missed 44 of 75 cases. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3432508/#T4">Read the paper</a></p></details>
    <details><summary>Peng · The 90.18% peak may overstate performance on new patients.</summary><p>The authors compared feature sets in 110 people. It is unclear whether each held-out person was excluded from every feature selection step. Leakage remains unconfirmed. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3834213/#pone-0079476-t003">Read the paper</a></p></details>
    <details><summary>Brown · Personal characteristics alone yielded 69.0% accuracy.</summary><p>The best binary model beat always predicting control by 24 correct predictions out of 171. Separately, control medication percentages total 97.3%. Check Table 2 before using that breakdown. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3460316/#T4">Read the paper</a></p></details>
    <details><summary>ADHD-200 Consortium · The winning score includes partial credit.</summary><p>119 of 195 points equals 61.0% of available points. Correct ADHD detection with the wrong subtype earned half a point, so exact accuracy remains unknown. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3433679/">Read the paper</a></p></details>
    <details><summary>Bohland · Site results imply 112 correct predictions out of 168.</summary><p>All six sites reconcile. The authors describe choosing the threshold to maximize accuracy. Performance with a threshold fixed in advance remains uncertain. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3527894/#T12">Read the paper</a></p></details>
    <details><summary>Cheng · All six rows fit, including 76.15% accuracy with all features.</summary><p>The combined features in the all-features row detected 62 of 98 ADHD cases and correctly identified 120 of 141 controls in internal leave-one-out validation. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3412279/#T2">Read the paper</a></p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/ADHD200.md">See the seven reviews and calculations</a></p>
    <h3>Four fMRI studies · What the accuracy figures mean</h3>
    <details><summary>Alves · 97.8% on matrices, unclear performance on new people</summary>
    <p>The main result is 176 correct out of 180 matrices. The authors created multiple windows per person. We could not verify separation by participant. The CNN figure gives 93.9% versus 92.0% in the table.</p></details>
    <details><summary>Wang · Three demographic p-values need clarification</summary>
    <p>All three match tests using percentages as counts out of 100. The paper reports groups of 373 and 402. All three comparisons remain significant when recalculated.</p></details>
    <details><summary>Sun · Which group does 82.1% sensitivity describe?</summary>
    <p>The figures fit 23 of 28 controls and 35 of 40 ADHD cases classified correctly. That makes 82.1% the rate for controls.</p></details>
    <details><summary>Rezaei · Accuracy falls four points in the authors’ follow-up</summary>
    <p>Training-only feature selection gave 74.2% accuracy. Prefer this estimate over the headline 78.2% when discussing internal validation.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/IMAGING_METRICS.md">Read the four reviews and source calculations</a></p>
    <h3>Public fMRI scans · 520 first volumes checked</h3>
    <p>All 437 NYU and 83 KKI runs had distinct first volumes. Separate scans of one person can still compromise a test of how well a model classifies new patients.</p>
    <details><summary>What the voxel comparison can detect</summary>
    <p>We decoded the first 3D image of each resting run. Among pairs with matching dimensions at the same site, 59 of 180 same-folder pairs exceeded 0.99 correlation on a sample grid. None of 98,407 pairs across folders exceeded it. Later time points and structural scans remain unchecked.</p></details>
    <h3>Can MRI models classify new patients?</h3>
    <section class="impact risk"><b>Possible training and test overlap · Firouzi et al.</b>
    <p>The authors report <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11489689/#Tab8">97.23% baseline accuracy</a> for ADHD versus typical development. Removing second scans only from testing leaves 70 of 174 first scans linked to a person listed in another fold. After removing inconsistent entries and checking public run availability, 68 of 172 still have a second run in another fold. Additional training exclusions could resolve this.</p></section>
    <p>The 97.23% and 99.05% averages also do not fit a single five-fold evaluation with one decision per listed first scan. Different exclusions or repeated fits could change that calculation. <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/VOXELS.md">See the public scan checks and fold arithmetic</a>.</p>
    <details><summary>Could recognizing repeats alone explain 97.23%?</summary>
    <p>Even perfect recognition of all possible repeats would require about 95.4% accuracy on the remaining entries to reach 97.23%. This hypothetical calculation uses the original fold lists and equally weighted fold scores. It cannot establish accuracy on new patients.</p></details>
    <section class="impact context"><b>Study labels · Accuracy fell 15.7 percentage points in our test</b>
    <p>We classified the same 172 test scans by copying the label of the most similar training image. The published model uses a different method. These results cannot correct its reported accuracy.</p>
    <p>Repeat participants allowed · <strong>69.8%</strong> (120 correct)<br>
    <meter min="0" max="100" value="69.767" style="width:100%" aria-label="Study labels with repeats">69.8%</meter></p>
    <p>Test participants excluded from training · <strong>54.1%</strong> (93 correct)<br>
    <meter min="0" max="100" value="54.07" style="width:100%" aria-label="Study labels without repeats">54.1%</meter></p>
    <p>Always choose the most common training class · <strong>62.2%</strong> (107 correct)<br>
    <meter min="0" max="100" value="62.209" style="width:100%" aria-label="Majority class baseline">62.2%</meter></p>
    <details><summary>Did the smaller training set explain the drop?</summary>
    <p>Keeping repeat participants and removing equally many unrelated second scans gave 69.3% on average across 1,000 draws. We matched the number removed in each class. The drop appears specific to excluding test participants in this experiment.</p></details>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/OBSERVED_LABELS.md">See all four tasks and controls</a></section>
    <section class="impact context"><b>Can a scan predict a coin flip?</b>
    <p>We gave each person a random binary label and copied the label from the most similar training scan. In the reconstructed unbalanced split, 57 of 172 test scans had another run from the same person as their closest match.</p>
    <p>Repeat participants allowed · <strong>66.5%</strong><br>
    <meter min="0" max="100" value="66.542" style="width:100%" aria-label="Random labels with repeat participants">66.5%</meter></p>
    <p>Test participants excluded from training · <strong>50.0%</strong><br>
    <meter min="0" max="100" value="50.028" style="width:100%" aria-label="Random labels with test participants excluded">50.0%</meter></p>
    <p>These are averages from 10,000 random assignments. This experiment shows a possible shortcut. It cannot tell us whether the published model used it or how well it diagnoses ADHD.</p>
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/RANDOM_LABELS.md">See the random-label experiment and controls</a></section>
    <details><summary>Check all four tasks and compare two other MRI studies</summary>
    <p>Potential overlap after excluding inconsistent records and missing public runs, counting each task separately</p>
    <ul><li>Balanced groups · 42 of 131</li><li>Unbalanced groups · 68 of 172</li><li>ADHD subtypes · 43 of 103</li><li>Three classes · 68 of 172</li></ul>
    <p>These are reconstructions from supplementary lists. Only the actual training records could confirm which scans entered each model.</p>
    <p><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7517519/#entropy-22-00893-t001">Zhang et al.</a> report 1,019 participants. Site rows total 797. Their 68.6% accuracy reproduces when each site counts equally.</p>
    <p><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7851168/">Zhang-James et al.</a> report held-out structural MRI AUCs of 0.64 in children and 0.56 in adults. The adult confidence interval includes chance. AUC measures ranking across thresholds.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/VALIDATION.md">See the fold counts and validation checks</a></p>
    <section class="impact risk"><b>Material limitation · SPECT diagnostic accuracy</b>
    <p>The reported perfect classification has no documented independent patient test. The scan comparison below shows different activity patterns.
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/IMAGING.md#material-limitation-in-a-spect-study">See the validation review and Table 1 recalculations</a>.</p></section>
    <h3>Follow-up · 40 regional tests need clarification</h3>
    <p>Using the published group sizes and assuming the spreads are standard deviations, none of the 40 F statistics in <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC8653781/#T3">Table 3</a> reproduced within rounding. The left caudate gives 8.41 versus 3.9 printed. All 40 point estimates still meet the nominal .05 threshold. With 1,006 ADHD cases, substituting 57 controls for 129 reconciles 38 rows within rounding. Both thalamus rows still differ. The actual regional sample sizes remain unknown.</p>
    <details><summary>Related SPECT papers · Where did the reference images come from?</summary>
    <p>Seven matches across papers emerged from a separate 49-figure screen. Six involved recurring teaching illustrations. The seventh links two papers outside ADHD. Compare the left columns below. The healthy and normal-BMI images look very similar in both views. The 2020 text describes three men while its caption refers to averaging. The source of the reference images needs clarification.</p>
    <div class="pair"><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4488529/#pone.0129659.g003">2015 · Healthy control, Fig. 3</a><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7683049/#jad-77-jad200655-g006">2020 · Normal BMI, Fig. 6</a></div>
    <p>Neither ADHD figure matched across papers. Three studies cite one control recruitment protocol. Participant overlap remains unknown.</p></details>
    <details><summary>Laboratory panels · 231 blot and 218 microscopy comparisons</summary>
    <p>The highest blot similarity involved two short actin strips. Similar lane shapes can produce a high score. Uncropped blots and original channels are needed to resolve possible reuse or splicing.</p></details>
    <p><a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/SPECT.md">Read the follow-up with calculations and source links</a></p>
    <p>Boxes show where similar features clustered. Confidence refers to the explanation for each match.
    Select a figure to open its source. The original images are unchanged.</p>
    <input type="checkbox" id="hideboxes"><label for="hideboxes"> Hide comparison boxes</label><div>"""]
    for i,title,confidence,note,labels in cases:
        hit = hits[i]
        pair = ''.join(panel(rows[int(hit[side])],hit['box'+str(j+1)],labels[j])
                       for j,side in enumerate(('left','right')))
        opened = ' open' if i == 116 else ''
        out.append(f'<details{opened}><summary>{title}<small>{confidence} confidence · Match #{i}</small></summary><p>{note}</p><div class="pair">{pair}</div></details>')
    out.append("""</div><p>The other four matches between papers involved similar brain backgrounds or chart labels.
    <a href="https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/IMAGING.md">See methods and detailed checks</a>.</p>""")
    return ''.join(out)
