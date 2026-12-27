// Editorial judgments keyed by PMID. Each applies to the named result only.
const rankedHeadlines={
 16950228:["context", "The symptom correlation combined adolescents with ADHD and healthy controls."],
 24259638:["context", "The medication overview covers evidence through August 2013."],
 27663939:["context", "The school completion finding describes an association with ADHD."],
 16669717:["context", "Adults reported prior community diagnoses in a survey."],
 15642646:["verify", "The scope of a correction to the reinforcement review remains unclear."],
 20410711:["risk", "The 9.2% estimate used a symptom threshold without requiring impairment in multiple settings."],
 21575934:["context", "Imaging differences in children and adults leave individual trajectories uncertain."],
 17577539:["context", "The same self-report questionnaire measured internet use and psychiatric symptoms."],
 27274255:["context", "Only five of 26 studies included children with both autism and ADHD."],
 16061767:["risk", "A change in ADHD subtype could be mistaken for remission."],
 15737942:["context", "Slow and variable processing appeared in all three clinical groups."],
 15949995:["context", "The cognitive-energetic model still needs direct measures of its proposed mechanisms."],
 26266467:["context", "The review found an association with socioeconomic disadvantage across different measures."],
 3989165:["none", "Only the citation was available for this 15-year follow-up."],
 14643117:["context", "The cortical maps came from 27 young people with ADHD and 46 controls."],
 17556405:["context", "How researchers define ADHD in older participants affects estimates of persistence."],
 17718779:["context", "An environmental association alone cannot establish a preventable cause."],
 14561061:["context", "Average response time and variability were related to different symptoms."],
 15520087:["context", "Coexisting psychiatric conditions were common in the quality-of-life sample."],
 15949994:["context", "Hyperactivity alone provides limited evidence that an animal model captures ADHD."],
 16116936:["context", "Two ambiguous effect sizes in the indexed abstract are decimal values."],
 20410727:["context", "Three distinct task dimensions do not establish three separate patient types."],
 25721181:["risk", "Working-memory gains did not establish a clear symptom benefit against active controls."],
 19627998:["context", "The proposed dopamine mechanism remains a hypothesis."],
 9725940:["none", "Only bibliographic information was available for this Scientific American article."],
 20385342:["context", "Referral patterns can change which girls appear in treatment studies."],
 16262992:["context", "The proposed link between timing and later cognitive control remains theoretical."],
 22474392:["context", "The proposed cognitive subgroups also occur among typically developing children."],
 15930054:["risk", "The comparison cannot establish that the brain activation pattern is specific to ADHD."],
 15950019:["context", "The 36.3% persistence estimate relied on adults recalling childhood ADHD."],
 23070149:["context", "The adult follow-up retained 65% of childhood cases and 76% of controls."],
 15950016:["match", "The reported reaction-time cycle of about 20 seconds fits the stated frequency."],
 10654654:["context", "Different diagnostic rules can change the mix of children studied."],
 31014101:["context", "Smaller differences in older groups cannot demonstrate individual catch-up."],
 18219621:["context", "The resting-state analysis had 39 participants despite measuring 90 brain regions."],
 22118249:["risk", "The MRI comparisons cannot establish that medication caused structural improvements."],
 9256586:["context", "The proposed anxiety and behavioral subtypes need direct treatment comparisons."],
 11431228:["context", "Teachers and parents reported different patterns of improvement with guanfacine."],
 23171097:["context", "Conviction rates were lower during medicated periods. Other circumstances could also change over time."],
 9821559:["context", "Medication response alone cannot identify the cause of ADHD."],
 11411784:["context", "Combining two tasks improved discrimination in the study sample."],
 11761287:["context", "The adolescents had both ADHD and oppositional defiant disorder."],
 19715181:["risk", "The neurofeedback benefit was less clear with blinded ratings or active controls."],
 27276220:["verify", "Seven imaging comparisons need a method check before their p-values can be interpreted."],
 17185283:["risk", "Adding the two exposure estimates gives 80,000 more cases than the joint model."],
 12547466:["context", "The two adult atomoxetine trials measured outcomes for ten weeks."],
 16774975:["match", "All six odds ratios fall inside their intervals. The DAT1 interval includes no association."],
 20159496:["context", "The three categories of emotional difficulty are a proposed framework."],
 20888040:["context", "The 2.09 rate ratio reproduces despite a small rounding difference in the control rate."],
 21300675:["match", "The reported 3.8-fold comparison is consistent with the rounded percentages."],
 22963644:["context", "Inherited and environmental risks can overlap."],
 30453134:["context", "The adult guidance draws partly on expert consensus."],
 18174822:["context", "The 35% figure is the high end of a range for college-age participants."],
 15869352:["context", "Children with ADHD were slower to respond as well as slower to stop."],
 11864714:["context", "Executive difficulties also appeared in other clinical groups."],
 9545994:["context", "Follow-up rates differed by 12 percentage points."],
 15950000:["context", "Stopping a response also requires detecting the cue and remembering the rule."],
 17569716:["risk", "Higher classroom productivity did not translate into clear gains in test scores or educational attainment."],
 26315982:["match", "The reported relative increases in obesity prevalence reproduce from the published percentages."],
 20148275:["context", "Shared family patterns cannot identify specific genes common to ADHD and autism."],
 10609822:["context", "The reported 70% increase in dopamine transporter density came from six adult patients."],
 18444058:["context", "Evidence for peer interventions came from structured recreational programs."],
 9670096:["context", "The stopping task did not distinguish ADHD from conduct disorder."],
 10591284:["context", "Anxiety changed the pattern of parent-reported treatment response in the MTA trial."],
 23086616:["risk", "The authors warn that pooled EEG differences overstate diagnostic usefulness."],
 16894395:["verify", "The reported adjustment covers variants within genes. Study-wide significance needs verification."],
 17318414:["context", "A dopamine-related subtype remains a hypothesis."],
 10654658:["context", "Behavioral similarities in rats cannot establish the cause of human ADHD."],
 25998281:["risk", "90% did not meet the childhood case definition. The age when symptoms began remains uncertain.", "PMC5814300"],
 8932963:["context", "The comparison group also sought evaluation at an ADHD clinic."],
 11068898:["context", "The reported 58% poor-outcome rate cannot predict how stimulant treatment would change risk."],
 9118321:["context", "The DRD4 repeat association cannot establish a causal mutation."],
 15056314:["context", "The executive task profiles overlapped across diagnoses."],
 19546859:["verify", "The 222 inherited variants came from a selected set. Overall variant burden was not elevated."],
 12411225:["context", "The atomoxetine safety observations cover six weeks."],
};
const judgments={
 24464188:["verify", "Two entries in the prevalence table need checking. The time trend remains uncertain.", "Table 2 gives an upper limit of 45.13 for a 3.32-point difference. A symmetric interval suggests about 5.14. The geography p-value fits six degrees of freedom rather than the printed one. The adjusted time trend allows a decline of 1.6 or an increase of 2.0 percentage points per decade.", "PMC4817588/#dyt261-T2"],
 18024590:["context", "The three-year delay describes cortical points across groups. Nearly half the children had one scan.", "The four waves contributed 446, 230, 118 and 30 scans. The 824 scans reconcile, but only 230 of 446 children had repeat imaging. The published precision concerns modeled cortical points and cannot be applied to an individual child.", "PMC2148343/#T2"],
 25733754:["context", "The 7.2% estimate cannot serve as a universal threshold for overdiagnosis.", "There were 179 estimates from 175 studies. Comparing a local diagnosis rate with this pooled estimate cannot determine whether individuals were correctly diagnosed. Rank 14 investigates differences between study methods.", ""],
 22976615:["context", "Teacher-based estimates ranged from 7.1% with full criteria to 13.3% using symptoms alone.", "The two estimates come from different sets of studies. For parents the corresponding figures were 6.1% and 8.8%. These comparisons show how definitions and samples matter, without isolating the effect of one rule.", "PMC3441936/#Tab1"],
 16420712:["risk", "A later paper treats 65% as meeting full criteria. The original estimate was about 15%.", "The concern applies to the citation. In a separate MTA follow-up, 104 of 175 participants who experienced full remission later had partial or full recurrence. Recurrence could not be assessed for 29. A single assessment cannot establish lasting recovery.", "PMC8810708/#T3"],
 15950004:["context", "The 76% twin estimate and the later 21.6% genetic estimate measure different things.", "The later study estimated the contribution tagged by common variants assuming 5% prevalence. The earlier review drew on 20 twin studies. Subtracting these percentages cannot tell us how much ADHD is environmental.", "PMC6481311/"],
 10591283:["context", "The trial found no significant direct advantage of combined care over medication management.", "Combined care beat comparison groups on some additional outcomes. A difference in which comparisons reached significance does not establish that the two active strategies differed. Later follow-up tracked changing treatments.", ""],
 30478444:["verify", "All 12 signals pass, but two different markers are named for the first locus.", "Table 1 names rs11420276. The annotation text names rs112984125. Verify the marker before reusing its odds ratio. Six loci also passed in the 2023 study, which reused earlier cohorts. Its other six signals still had p below .0008. This comparison cannot measure independent replication. The original effect estimates were small, with risk-oriented odds ratios around 1.08 to 1.20.", "PMC6481311/#T1"],
 16919409:["risk","A 2024 paper reverses the direction of one brain-region finding.","The indexed abstract reports increased left sensorimotor activity. Reference 52 in the later paper describes a decrease. This affects the later summary of prior research. The precise scope of the 2012 erratum remains unresolved.","PMC11074862/"],
 38715980:["risk","Reference 52 describes the left sensorimotor finding in the opposite direction.","This paper describes a decrease in a summary of earlier work. The currently indexed Zang abstract reports an increase. This affects the background comparison and does not establish a problem with the new classification model.","PMC11074862/"],
 15950006:["context", "A group difference on executive tasks leaves substantial overlap between individuals.", "The reported effect sizes of 0.46 to 0.69 imply about 73–82% overlap if scores follow normal distributions with equal variance. That illustration cannot establish a diagnostic cutoff.", ""],
 15841682:["context", "A 97.9% accuracy figure does not tell you how often a positive screen is correct.", "Six questions were selected to fit clinical ratings in the NCS-R. In a separate sample of 40 patients with major depression, 14 screened positive. Eleven met symptom-count criteria and three met full DSM-IV criteria. That small sample illustrates why clinical context matters.", "PMC5946096/"],
 16585449:["context", "The US estimate of 4.4% relied on 154 clinical interviews and statistical imputation.", "Table 1 gives about 4.22% by simple weighting. A simpler model for cross-country comparison gave 5.2% in the same US survey. The paper used ten imputed datasets. The lowest-risk group comprised 85.8% of the sample, so even a hypothetical 0.5% rate there would add 0.43 percentage points. The authors did not apply DSM-IV’s diagnostic hierarchy rule.", "PMC2859678/#T1"],
 17541055:["context", "The 5.29% estimate is a pooled childhood rate, with substantial variation across studies.", "The later analysis at rank 14 estimates a 2.32 percentage point higher prevalence without an impairment requirement. Changing the definition can shift a rate by more than the gap between the two headline estimates at ranks 2 and 12.", "PMC4817588/#dyt261-T2"],
 9000892:["context", "The inhibition theory predicts a pattern of deficits. How universal is it?", "The later review at rank 5 found moderate average differences across 83 studies, with substantial variation between people. That supports an association. It cannot establish that impaired inhibition causes every case.", ""],
 22912605:["risk", "The classifier missed every ADHD case at two sites.", "Combined three-class accuracy reached 73% at KKI and 76% at OHSU. Binary sensitivity was zero at both sites and 24% overall in Table 4.", "PMC3419970/#T4"],
 22969710:["verify", "One row cannot fit the 169-person test set.", "ReHo accuracy implies 96 correct overall, yet its specificity requires at least 121 correct controls under simple pooled counting. Check averaging and exclusions. The combined model fits and missed 44 of 75 cases.", "PMC3432508/#T4"],
 24260229:["risk", "The 90.18% peak may overstate performance on new patients.", "The authors compared feature sets in 110 people. It is unclear whether each held-out person was excluded from every feature selection step. Leakage remains unconfirmed.", "PMC3834213/#pone-0079476-t003"],
 23060754:["verify", "Personal characteristics alone yielded 69.0% accuracy.", "The best binary model beat always predicting control by 24 correct predictions out of 171. Separately, control medication percentages total 97.3%. Check Table 2 before using that breakdown.", "PMC3460316/#T4"],
 22973200:["context", "The winning score includes partial credit.", "119 of 195 points equals 61.0% of available points. Correct ADHD detection with the wrong subtype earned half a point, so exact accuracy remains unknown.", "PMC3433679/"],
 23267318:["context", "Site results imply 112 correct predictions out of 168.", "All six sites reconcile. The authors describe choosing the threshold to maximize accuracy. Performance with a threshold fixed in advance remains uncertain.", "PMC3527894/#T12"],
 22888314:["match", "All six rows fit, including 76.15% accuracy with all features.", "The combined features in the all-features row detected 62 of 98 ADHD cases and correctly identified 120 of 141 controls in internal leave-one-out validation.", "PMC3412279/#T2"],
 20410712:["verify", "Frontal gray matter gives p ≈ .013, ten times the printed .0013.", "F(1,47) = 6.67 still meets .05 after brain volume adjustment. It narrowly misses .0125 in our illustrative four-lobe correction.", "PMC2829134/"],
 19730275:["verify", "Two thinning results remain below .05. A fluid result conflicts.", "Global thickness gives p = .0204 and .0148, above the reported bounds. For cerebrospinal fluid, F(1,43) = 41 conflicts with p = .84. A missing decimal could explain it. Verify the original output.", "PMC2891193/"],
 22065528:["context", "Usable scans covered 29% of the ADHD group and 45% of comparisons.", "The 33-year follow-up retained 59 of 207 and 80 of 178 for MRI. Unequal availability limits generalization. Cortese used the same original cohort.", "PMC3554238/#T1"],
 23566821:["context", "Diffusion scans covered 25% of the ADHD group and 37% of comparisons.", "Usable data remained for 51 of 207 and 66 of 178. The gap includes losses before scanning. This study shares the original cohort with Proal.", "PMC3720804/#T1"],
 22418014:["verify", "All ten baseline differences hold up at .01 despite two small discrepancies.", "Right frontal and occipital t values give 3.98 and 2.96 versus 4.1 and 2.9. The 837 scans came from 465 children. We did not refit the developmental curves.", "PMC10376909/#T2"],
 23726514:["context", "Men made up 67% of the remitted group and 43% of the persistent group.", "The sex imbalance holds under both Fisher and Pearson tests. The authors examined sex interactions. These counts cannot establish what explains the cortical trajectories.", "PMC5922431/#T1"],
 18841089:["risk", "Neither highlighted tract survives correction across nine comparisons.", "The authors tested each tract at .05. Both findings (.017 and .020) drop out under our Bonferroni and Benjamini–Hochberg checks. Treat them as exploratory.", "PMC2819371/#T2"],
 23582873:["context", "One of three sibling findings meets the stricter primary threshold.", "The authors used .05 for sibling follow-ups. Only the anterior thalamic radiation clears .006 in siblings. One other comparison moved from .04 to .07 after five exclusions.", "PMC3633105/#T2"],
 25956761:["context", "Two pooled associations survive correction across 44 tests.", "Our approximate comparisons between ADHD and control correlations gave p = .442 and .085. The evidence does not establish that either association differs by diagnosis.", "PMC4515357/#T3"],
 21334568:["context", "The motion test leaves room for substantial differences.", "After two exclusions per group, p ≈ .19 reproduces. The estimated 95% interval spans −1.12 to 0.22 standard deviations. This leaves uncertainty about motion in the remaining 36 children.", "PMC3150529/"],
 20728873:["context", "No Figure 2 connection survived correction for multiple comparisons.", "The authors clearly label these results as exploratory in the text. Twelve regions allow 66 pairs. The separate Figure 1 voxel analysis passed correction.", "PMC2997893/"],
 23382713:["verify", "One classifier reports 77.0% accuracy where the rates imply 76.0%.", "For the combined subtype under procedure 5, sensitivity and specificity imply 79 correct out of 104. Check the averaging rule. The other five comparisons differ by less than 0.062 percentage points.", "PMC3563110/#T3"],
 24565362:["verify", "Subgroup counts leave 25 outside the analysis, yet the text says 26 excluded.", "The primary motion exclusions reconcile. Separately, the sex comparison gives p = .378 versus .038 printed. The recalculation supports the authors’ description of no significant sex difference.", "PMC3961844/#T1"],
 22153589:["match", "All 551 participants in the final analysis are accounted for.", "Eight ADHD participants were excluded for motion and twelve controls for medication information or use. Boys made up 80% versus 53%. The model adjusted for gender, age and movement.", "PMC3479644/#T1"],
 26109476:["verify", "Head motion gives p ≈ .22 versus .25, with no change at .05.", "Both standard independent tests give about .22. The authors report a .99 correlation between brain maps with and without motion adjustment. We did not reproduce those maps.", "PMC4562390/#T1"],
 23696790:["risk", "Only one of three regions showed a significant change over time.", "The abstract lists all three beside a 24% increase. Only ventral striatum changed significantly within ADHD. Caudate and putamen differed between groups at follow-up. The percentage uncertainty needs clarification.", "PMC3655054/#pone-0063023-t003"],
 24586543:["verify", "The right ventral interaction gives p = .086 despite a bilateral claim.", "The table marks it as a trend. Left ventral and left dorsal interactions pass .05. This concerns the difference between reward anticipation and delivery.", "PMC3935853/#pone-0089129-t002"],
 22262882:["context", "The dopamine association appeared after treatment.", "The inattention correlation of .70 gives p ≈ .00059 in 20 adults. A baseline challenge did not establish a pretreatment predictor.", "PMC3350870/"],
 20856250:["verify", "A motivation correlation gives p ≈ .012 versus the printed <.01.", "For 86 participants, r = .27 still passes the prespecified .05 level. The midbrain result also holds up.", "PMC3010326/#T3"],
 23928090:["match", "Both reward meta-analysis Z tests reproduce.", "The overall standardized difference of .48 gives an approximate 95% interval of .24 to .72. The narrower task selection overlaps the full set. We did not refit the meta-analysis.", "PMC3989497/"],
 21784302:["context", "Direct medication comparisons found no significant change.", "A separate post hoc test supported normalization at p = .04. The direct on/off comparisons for amygdala activity and connectivity were inconclusive.", "PMC3155780/"],
 21073458:["match", "The medication, diagnosis and motivation interaction reproduces.", "F(1,17) = 8.904 gives p = .0083. The study retained 18 matched pairs and included known responders in an unblinded design.", "PMC4754961/"],
 19755575:["context", "Symptoms improved, while the Stroop change remained uncertain.", "In 16 known responders, mean interference fell from 143.7 to 129.0 with reported p = .27. Three demographic statistics labeled t appear to use F tests.", "PMC3289412/#T2"],
 21664605:["verify", "Positive correlations below .40 conflict with the stated p < .05.", "With 12 boys a two-sided Pearson test requires a magnitude above .576. Verify the inequality for the placebo group. This leaves the separate medication contrast open.", "PMC3139835/"],
 19281801:["verify", "Identical reaction time means conflict with a reported t of .73.", "Omission tests also disagree with the SD labels. The matching-task result crosses .05 under a literal reading. Check whether the table uses standard errors. Four separate correlations agree with the plotted points within .01.", "PMC4721585/#T2"],
 19917597:["verify", "The overall amygdala test gives p = .0048 versus >.01 printed.", "The four-group result is stronger than printed. The ADHD versus control follow-up was reported at .05 and is sensitive to multiple comparisons.", "PMC3075433/"],
 18724253:["context", "The prefrontal follow-up used a five-voxel threshold.", "The usual whole-brain procedure required 72 voxels. Four whole-brain correlation significance labels agree with nominal calculations. The exploratory follow-up used a more permissive threshold.", "PMC3932630/#T2"],
 22613230:["verify","The reported 54% male share cannot be rounded from 12 children.","Table 1 and the abstract list 12 children with ADHD. Six boys would give 50% and seven would give 58%. A group of 13 would fit the sex and subtype percentages. The actual denominator needs verification.","PMC3383331/"],
 25338631:["verify","The education test statistic conflicts with its reported probability.","Table 1 gives t(34) = .44 with p below .001. That statistic gives p about .663. Recalculation from the adult group summaries gives t about 4.38 and supports p below .001. This check concerns education only.","PMC4483558/#nsu135-T1"],
 26157971:["verify","Two reported behavioral effects depend on the cutoff. One set of response rates totals 102.9%.","The paper marks reaction-time variability and wrong-button errors significant at .05. Both miss the .025 cutoff in the behavioral methods. Six of eight rate totals also fall outside rounding limits under the stated definitions. The frontal change would remain significant at .05 after removing any one child under the reported paired analysis. WHO lists retrospective registration. The primary outcome names the frontal region without specifying channel 10.","PMC4478959/#t004"],
 26157979:["verify","The parietal signals were nearly equal after dosing. The appendix also mixes group summaries.","The larger change on atomoxetine (p = .028) mainly reflects a lower starting value. After dosing, channel 22 averaged .050 on medication and .048 on placebo. The appendix labels two post-medication mean and SD pairs as controls. The frontal change would remain significant at .05 after removing any one child under the reported paired analysis. WHO lists retrospective registration. The primary outcome names the frontal region without specifying channel 10.","PMC4478726/#t004"],
 24179746:["context","Methylphenidate changed the frontal signal. Task performance remained uncertain.","In 16 children the change at right channel 10 differed from placebo (p = .002). The estimated difference in no-go accuracy was 0.03 percentage points, with a 95% interval from −5.94 to +6.00. Neither go accuracy nor reaction time differed significantly either. The frontal change would remain significant at .05 after removing any one child under the reported paired analysis. WHO lists retrospective registration. The primary outcome names the frontal region without specifying channel 10.","PMC3757725/#t0015"],
 25379431:["verify","Five comparisons with healthy controls need clarification.","The reported means and SDs cannot reproduce five of 12 Table 2 test statistics under independent tests with 16 per group. The separate atomoxetine versus placebo signal holds at p = .018, despite two stars indicating p below .01. No task measure reached .05. The frontal change would remain significant at .05 after removing any one child under the reported paired analysis. WHO lists retrospective registration. The registry specifies four days off medication before each session. The report says two.","PMC4215398/#t0010"],
 37033327:["verify", "The review counted 32 healthy controls as children with ADHD.", "The two original studies describe matched healthy controls. Reclassifying them changes the review’s ADHD tally from 468 to 436 across 645 study entries. Three Nagashima citation labels also point to different drug or task combinations in the bibliography.", "PMC10078617/#T1"],
 34828721:["context", "The number of usable scan pairs is unclear for each brain region.", "The study lists 24 children with ADHD. Three of four reported probabilities fit exact signed-rank calculations with 13 to 16 nonzero pairs under a no-ties assumption. The actual counts require confirmation. Controls were assessed at baseline only.", "PMC8623097/#children-08-01008-t002"],
 32377545:["verify", "The direct medication versus placebo comparison narrowly misses the study’s cutoff.", "For angry faces, left channel 18 gives adjusted p = .05076 for the difference in changes. The full rounding range stays above .05. The response after medication versus baseline passes at .04837. Five of 17 starred rows miss the stated threshold throughout their rounding ranges.", "PMC7201297/#t004"],
 32206679:["context", "One of five symptom correlations sits near the cutoff after accounting for three covariates.", "All five probabilities fit ordinary Pearson tests. If both variables were adjusted for age, sex and education, Figure 5b gives p between .0474 and .0539 allowing for rounding. Four others stay below .05.", "PMC7064804/#f5"],
 32082132:["context", "Adjacent connectivity windows share 119 of 120 samples.", "Nearby time points provide limited independent evidence. The strongest reported group difference gives p about .00147. An illustrative correction for 40 time points gives .059. The exact timing needs a test that accounts for overlap.", "PMC7005005/#F8"],
 35069142:["risk", "Both genotype groups showed similar brain oxygenation changes after methylphenidate.", "On channel 10 the changes were 23.4 and 23.6 in the same units. Only the larger group reached significance. Separate within-group tests cannot establish a treatment response difference by genotype. A direct interaction estimate is needed.", "PMC8766417/#T3"],
 36937678:["verify", "The supplementary graph suggests decimal errors in three brain channels.", "Using Table 3 gives p above .90 for channels 4 and 34. Treating the plotted half-spans as SDs restores nominal significance on all six channels. The graph places the control mean for channel 44 near .045 versus .4495 printed. Exact test statistics remain unresolved.", "PMC10017865/#T4"],
 33064134:["context", "The reported tests appear two-sided. The spectroscopy conclusion holds either way.", "The stated one-sided tests give p about .313, .567 and .276. None detects a difference. The glutamate effect size is about .05 from the group summaries versus .13 reported.", "PMC7568198/#zld200153t1"],
 39360303:["verify", "The Results assign seven brain channels to a different subgroup than the figure does.", "Figure 3, the supplement and abstract support the comparison of ADHD plus learning disabilities with ADHD alone. The paragraph names oppositional defiant disorder instead. That comparison has no significant channels. Another 17 nominally significant comparisons in the supplement lack circles in the figure.", "PMC11443291/#f3-ap-25-4-485"],
 34872241:["context", "Three retinal sectors survive correction across 14 comparisons. Neither whole-eye mean does.", "If only the two means are considered together, both pass. Of 210 correlations with symptoms and test performance, 17 have p below .05 and none survives correction across all 210. These are sensitivity checks using the printed probabilities.", "PMC8721295/#t3-pi-2021-0167"],
 39691630:["context", "The authors corrected brain activation tests for multiple comparisons. Connectivity remained exploratory.", "The paper lists 15 corrected activation findings and 19 uncorrected connections. If all 780 possible pairs per condition were screened, none of those connections passes a Bonferroni check under a standard two-group test. The next analysis mentions 18 indicators.", "PMC11651133/#t0003"],
 32265436:["verify", "Two genetic comparisons reverse direction under the PET paper’s stated coding.", "Table 1 implies fewer copies of the rs1328684 minor allele and more of rs130058 in ADHD than in controls. The discussion says the opposite. For the PET interaction, F = 1.61 gives p = .0051, above the .001 cutoff. A second interaction passes only with the table’s F, which conflicts with the text. The 82% classifier accuracy was not retested.", "PMC7138849/#Tab3"],
 35492708:["match", "All four SPECT correlations match the plots within .01.", "The right caudate symptom association stayed below p = .05 after each single-point omission. For the striatum, omitting one point moved p from .010 to about .055. The full data support the reported correlations. The plots cannot authenticate the original scans.", "PMC9046584/#F5"],
 37767136:["risk", "Test diagnoses may have influenced which brain regions produced the 83.24% result.", "Figure 1 places region selection before the test split. Each child contributes to 148 of 149 group maps. If their combined map was reused, the test was not independent. The accuracy fits 308 of 370 repeated decisions. All seven CNN rows fit reversed class denominators under fixed splits.", "PMC10520784/#F1"],
 34594183:["verify", "The supplement repeats 15 structural MRI comparisons and omits the diffusion-only tests.", "A separate table shows that adding structural MRI improved ranking but reduced ADHD sensitivity from 62.99% to 60.90%. Accuracy rose just 0.34 percentage points (p = .2245). The missing comparisons need the original results.", "PMC8477011/#T4"],
 34044207:["context", "Adding MRI, tasks and demographics to ratings raised accuracy from 92.6% to 94.4%.", "With five balanced folds, that is three more correct classifications among 162 children. The combined model cannot isolate the value of MRI. Its significance test compared performance with chance.", "PMC8167232/#tbl0005"],
 32327965:["verify", "Two test statistics exceed what the reported EEG accuracy comparisons allow at the fold level.", "The networks scored 88%, 86% and 78%. With two adults per test fold, ordinary paired tests of the 400 fold accuracies could reach at most 5.05 and 10.61 in absolute value. The paper reports 34 and 132. The test inputs need clarification before relying on the significance claims.", "PMC7160297/#F4"],
 36292233:["context", "EEG accuracy fell from 95.57% to 77.93% when each person was held out.", "Figure 3 shows 185 versus 921 errors in 4,173 signals. The best voting rule changed, but all 14 channels and 12 voting rows scored lower with people held out. These are four-second signals. Patient-level accuracy remains unknown.", "PMC9600696/#diagnostics-12-02544-f003"],
 38534873:["risk", "The 99.1% accuracy counts EEG segments. Accuracy for a new child remains unknown.", "The model classified 8,084 of 8,158 segments correctly from 121 children. The paper describes random folds and leaves subject-wise evaluation for future work. Across five models the sensitivity and specificity columns appear reversed relative to the stated class labels.", "PMC10968027/#biomimetics-09-00188-f005"],
 38379973:["context", "The 11-channel EEG model had higher recall, while 14 channels gave higher accuracy.", "The researchers held out separate children for testing. The 11-channel and 14-channel models scored 77.32% and 78.57% accuracy, respectively. Their F1 scores differed by only .001. The results leave the best electrode set open.", "PMC10877365/#tbl0110"],
 23696841:["verify","ADHD sensitivity was 75.9% in Results. The discussion gives 81.5%.","The higher number matches positive predictive value. The counts support 22 of 29 ADHD cases detected and 24 of 29 healthy controls correctly identified. Only two of six regions in Table 3 survived correction.","PMC3656087/#pone-0063660-g001"],
 23162440:["risk","The best overall model missed 40 of 78 ADHD cases.","The six sites give 119 correct out of 171, consistent with 69.59% accuracy. Only 38 ADHD cases were detected. At Kennedy Krieger all four models missed all three cases.","PMC3499771/#T4"],
 29664902:["risk","The MRI model missed 42 of 77 ADHD cases.","The reported 67.25% accuracy fits 35 of 77 ADHD cases and 80 of 94 controls correctly classified. The training counts add to 770 versus 776 stated. The holdout result still reconciles.","PMC5903601/#pone.0194856.t005"],
 28943846:["match","All 19 classification rows fit the reported group sizes.","Across 20 rounds of cross-validation, the four rates in each row can be reconciled within rounding. The same 215 people contributed repeatedly. The best combined model reached 67.7% balanced accuracy.","PMC5596085/#T2"],
 39741130:["verify","The 81% test accuracy fits. Sensitivity rests on just 18 ADHD cases.","The selected model detected 14 of 18 cases. The reported sensitivity interval is 64–92%. A 95% Wilson interval gives 55–91%. All six printed intervals fit a calculation using 36 as the denominator, which warrants checking.","PMC11688437/#Fig3"],
 35729503:["verify","The wearable advantage holds despite conflicting table labels.","Each group totals 55 despite labels of 76. The wearable detected 52 cases versus 42 for SNAP-IV. Table 2 appears to swap sensitivity and specificity. Both differences remain significant for every possible pairing of the counts.","PMC9214968/#Tab1"],
 36291301:["risk","Six inputs closely match conversions of cluster probabilities.","Cluster probabilities cannot establish the effect size at one peak. The download also has 152 ADHD coordinates versus 149 in the text. The impact on the review’s conclusions is unknown.","PMC9599506/"],
 26307356:["verify","Three atlases place both reported peaks outside the caudate.","In Figure 1 the reported locations appear about 14–16 mm and 24–26 mm from the nearest blue areas. Two reviews reused both coordinates. The estimates depend on image alignment. The original maps are needed to resolve this.","PMC4854937/#Fig1"],
 31752659:["risk","Local overlap disappeared when either of two coordinates was removed.","The shared ADHD and dyslexia cluster appeared only at the relaxed cutoff. Removing just one coordinate from Yang or Tamboer erased it in our analysis. Tamboer’s group difference failed correction for multiple comparisons. We did not reproduce the review’s corrected conjunction test.","PMC6873566/"],
 18590567:["context", "Four primary papers also appear in a later structural MRI review.", "The seven comparisons from six papers reconcile. Shared papers account for 173 of 257 entries here. Agreement with McGrath and Stoodley draws partly on the same evidence.", "PMC2453122/#T1"],
 24314347:["context", "The 212 entries come from 14 datasets across 10 references.", "Four papers contribute two contrasts each. Counting one per paper gives 153 entries, with further overlap possible. The authors report similar findings after accounting for overlap.", "PMC4183380/#t0020"],
 22983386:["context", "The 55 papers give an approximate participant count.", "The authors removed complete overlap and reported 741 ADHD and 801 comparison participants. They acknowledge partial overlap remains possible.", "PMC3879048/#T1"],
 26846227:["context", "Four of five reports used largely overlapping samples.", "The authors appropriately withheld a pooled estimate for these executive tasks in conduct and oppositional disorders. ADHD was a comparison or co-occurring condition.", "PMC4762933/#Tab3"],
 30790635:["verify", "One table lists a single experiment despite a stated minimum of 17.", "The journal supplement lists 43 functional MRI rows in that direction. Rows and experiments can differ. Two sample sizes also conflict with primary reports. The main analysis found no consistent regional pattern.", "PMC7966818/#T1"],
 39418298:['risk','97.8% accuracy is for 180 matrices. Performance on new people remains unverified.','The LSTM figure gives 176/180. The paper describes 120 participants and 600 sliding-window matrices. We could not verify participant separation. The CNN panel gives 169/180 (93.9%) versus 92.0% in Table 4.','PMC11486369/#pone.0305630.g002'],
 36746929:['verify','Three demographic p-values match percentages treated as counts out of 100.','None reproduces with the stated 373 cases and 402 controls under standard chi-square tests, even allowing rounding. All three differences remain significant. This does not resolve classifier validity.','PMC9902465/#Tab2'],
 32210565:['verify','The 85.3% accuracy fits, but the sensitivity appears to refer to controls.','The three rates fit 23 of 28 controls and 35 of 40 ADHD cases classified correctly. Confirm which class was positive. The best result came from 100 feature counts.','PMC7071874/#F0002'],
 36061501:['context','Accuracy fell from 78.2% to 74.2% with training-only feature selection.','Prefer the authors’ Table 3 check. The initial Table 2 also gives random forest higher sensitivity than gradient boosting, contrary to the text.','PMC9433545/#T3'],
 39424632:['risk','The 97.23% baseline accuracy may include people represented in training.','Removing second scans only from the test fold leaves 70 of 174 first-scan entries with the same person listed in other folds in Table S3. After checking public run availability and excluding inconsistent records, 68 of 172 remain. Actual training lists are needed to verify overlap.','PMC11489689/#Tab8'],
 33286662:['verify','Site rows add to 797 participants while the paper reports 1,019.','The 68.6% equal-site mean reproduces. Weighting by the disputed site totals gives 66.1%. The KKI sex counts also disagree with the ADHD subtotal.','PMC7517519/#entropy-22-00893-t001'],
 33526765:['context','The adult MRI model scored 0.56 AUC on held-out data, with chance inside the interval.','The age-specific MRI-only models had test AUCs of 0.56 in adults (95% CI 0.49–0.62) and 0.64 in children (0.58–0.69). AUC describes ranking across thresholds.','PMC7851168/'],
 34899414:['risk','The reported 100% SPECT sensitivity and specificity lack a documented test in independent patients.','The post-hoc analysis compared ADHD without comorbidity with healthy controls. Accuracy in new patients remains unknown. Table 1 also conflicts with the text on age and race. None of 40 Table 3 F statistics reproduced under ordinary one-way ANOVA with the stated group sizes and assumed SDs. All 40 central estimates remain nominally significant. See Image forensics for assumptions.','PMC8653781/#T1'],
 16023516:['verify','An indexed erratum may affect the interpretation of this overview.','Check the corrected text before quoting the proposed mechanisms.'],
 12003449:['risk','Estimated persistence changed from 5% to 46% depending on who reported symptoms.','The choice of informant materially changes the estimate. Both figures refer to the same follow-up.'],
 11211365:['context','The 12-point difference uses a secondary definition of treatment success.','The comparison uses a different outcome from the primary MTA analysis.'],
 7717410:['match','Both reported genetic association p-values reproduce after rounding.','Repeating the analysis with fewer diagnoses does not provide an independent replication.'],
 27866355:['context','All 20 surveys relied on a US model to estimate diagnoses.','The validity of country comparisons depends on how well this model transfers.'],
 11694667:['context','The abstract reports no difference between the two higher doses.','A claim of equivalence would require an appropriate margin and a sufficiently precise comparison.'],
 19625983:['match','All 12 sleep comparisons agree within rounding. One sits at p = .050.','The daytime sleepiness result could fall on either side of .05 before rounding.'],
 9065532:['verify','The groups were described as age-matched but their mean ages differed by two years.','Check the matching and adjustment methods before attributing structural differences to ADHD.'],
 27073011:['risk','The interval suggests an effect, but the reported p-value does not.','The estimate 0.06 falls below 0.18–0.29 and p = .63 conflicts with an interval above zero under the usual test. Verify the lower sign before claiming an association.'],
 30986731:['verify','A possible missing decimal leaves the diet estimate uncertain.','The abstract prints 044 as the lower limit for an odds ratio of 0.65. Verify the original interval before quoting the precision.'],
 35191798:['verify','The reported risk ratio exceeds its upper confidence limit.','The ratio is 1.43 against limits of 1.35–1.41. All values exceed 1, but the magnitude and precision need source verification.'],
 36977764:['context','The full-text interval crosses zero. The abstract has a sign discrepancy.','For total ADHD symptoms across 14 trials the table gives −0.01 to +0.25, p = .06. This supports the authors’ conclusion. Use the table for this outcome.','PMC10208955'],
 37576338:['context','Figure 3 supports a negative effect despite the sign mismatch in the text.','The plot gives −0.46 [−0.85, −0.07]. Reweighting the ten printed effects gives −0.458. Use the figure for this estimate.','PMC10415683/#F3'],
 39389122:['context','The flagged interval refers to autism. It does not assess ADHD.','The odds ratio of 1.34 exceeds the printed upper limit of 1.0 in a separate outcome. Exclude it from ADHD conclusions.'],
 40084538:['risk','The yoga interval suggests a decrease while the estimate is near zero.','The body repeats 0.01 [−0.50, −0.48] with p = .97. Figure 3 combines exercise types. Avoid using this subgroup result until the original analysis is verified.','PMC11907377'],
 40661882:['verify','Figure 9 repeats an interval that excludes its own estimate.','The estimate −0.14 falls outside −0.68 to −0.40. The sign is consistent but the size of the intensity difference remains uncertain.','PMC12256947'],
 41283992:['context','Reversing the printed limits resolves the mismatch. The direction holds.','The estimate −1.24 lies between −1.63 and −0.84. Both endpoints remain below zero.'],
 32686635:['context','Table 4 resolves the interval typo. The association still points downward.','At 60–90 days the table gives 0.51 [0.42, 0.61]. The prose ends the interval at 0.41. This observational comparison cannot establish prevention.','PMC7372158/#tab04'],
 36498210:['context','Table 3 confirms the direction of the association despite conflicting limits.','The table gives 1.79 [1.58, 2.02]. Both the table and prose place the interval above 1.','PMC9740780/#ijerph-19-16138-t003'],
 32337582:['verify','The unadjusted obesity estimate sits outside both printed limits.','The paper repeats 2.24 [2.12, 1.38]. The sibling comparison of 1.06 [0.82, 1.36] answers a different question.'],
 33384637:['risk','Some coefficients and odds ratios imply opposite directions.','In Table 2C, exp(−0.654) is 0.520 while the anxiety/depression row gives 1.923. Verify reference groups and model output before interpreting direction.','PMC7769943/#T5'],
 36297016:['verify','The review repeats a malformed lower bound from an earlier abstract.','Verify the value printed as 044 in PMID 30986731. Repetition adds no independent support.'],
 39850178:['verify','The review repeats a malformed lower bound from an earlier abstract.','Verify the value printed as 044 in PMID 30986731. Repetition adds no independent support.'],
 19738093:['risk','Five plotted slopes disagree in sign with the printed correlations.','The direction of the association needs verification before reuse. The archived figure and text disagree, and the correction’s scope remains open.','PMC2958516/#F3'],
 28219628:['verify','Missing decimal points may distort extracted brain-volume estimates.','Check the typeset tables and erratum before quoting the flagged effect sizes.'],
 24342384:['verify','The prevalence figures use different denominators. Rounding alone cannot reconcile them.','The weighted totals needed to resolve this gap are unavailable here.'],
 26504617:['context','A recalculated test differs, but both results remain below p = .01.','The standard calculation assumes independent observations. A different testing method could explain the gap.'],
 12509574:['risk','A larger follow-up review found no clear protective association.','Treat the earlier protection claim as uncertain. The later analysis separated outcomes and used a different study set.','PMC6688478'],
 22947230:['context','The 72% figure counts favorable outcomes across studies, including stability.','It cannot estimate the percentage of patients who improved.'],
 24231201:['risk','Positive effects are paired with entirely negative intervals.','Verify which direction the scales use before interpreting benefit or harm.'],
 26954373:['risk','Recalculation changes the inference about missing data.','Verify the test before using it to justify assumptions about missing observations.'],
 26321911:['verify','The reported probabilities fit paired t tests, despite the F labels.','The choice of test changes which side of .05 these results fall on. Confirm the label before interpreting significance.'],
 37479785:['risk','The imaging differences lost statistical significance in higher-quality datasets.','Across 129 white-matter studies, the conclusion depended on study selection. The restricted analysis alone cannot establish absence of a difference.'],
 27179355:['risk','Parents reported symptom improvement. Independent raters found no clear symptom change.','Across 16 preschool studies, the conclusion depends on who rated symptoms. Independent assessments did find improvement in negative parenting.'],
 35157020:['context','The mortality estimate varied substantially between studies.','The pooled relative risk was 2.13 [1.13, 4.02] across eight studies with I² = 98%. The authors rated confidence low.'],
 26928969:['context','A brief scale missed about 17% of cases at the studied cutoff.','Sensitivity was 0.83 and specificity 0.84. A screening score alone cannot establish a diagnosis.'],
 34958872:['context','No tool met both accuracy thresholds in the combined symptom analysis.','An area under the curve of 0.82 does not give the probability that a positive screen is correct.'],
 33492530:['context','The two genetic scores explained roughly 4% of variation.','Squaring the correlations gives 3.6% and 4.0%. This is distinct from overall heritability.'],
 35988304:['context','The genetic scores did not clearly predict persistence.','An association with diagnosis need not predict future symptoms. The pooled persistence estimate was OR 1.09, p = .62.'],
 29288161:['context','Family factors may contribute to the association with prenatal smoking.','The pooled odds ratio of 1.60 cannot establish causation from observational comparisons.'],
 33069318:['context','Repeated smoking estimates may reflect overlapping evidence.','The odds ratio of 1.60 also appears in PMID 29288161. Avoid counting it as independent replication.'],
 27554190:['context','The CBT estimate was smaller against active controls than waiting lists.','Both estimates favored CBT. Separate trial sets cannot establish that the estimates differ significantly.'],
};
for(const paper of cited){
 if(paper.deepReview){
  const review=paper.deepReview;
  judgments[paper.pmid]=[review.level,review.headline,review.analysis];
  continue;
 }
 const headline=rankedHeadlines[paper.pmid];
 if(headline){
  const [level,line,source]=headline;
  judgments[paper.pmid]=[level,line,paper.insight,source];
 }
}
const labels={risk:'Potentially material',verify:'Needs verification',context:'Interpretation note',match:'Checks matched',none:'Not assessed'};
const descriptions={
 risk:'Could change the direction, statistical conclusion, or whether to rely on a specific result. Includes retractions and sensitivity findings. A flagged result alone does not invalidate a paper.',
 verify:'A discrepancy, notice or source question needs verification. Its impact remains uncertain.',
 context:'A limitation, interpretation point or resolved discrepancy. Read the finding before using the estimate.',
 match:'The checks performed agreed within tolerance. Study quality and other results remain open.',
 none:'No applicable numerical result or substantive review was available for this screen.'
};
function trialFinding(p){
 const model=p.comparison?.changed==='1', omitted=p.omissions?.filter(r=>+r.changed)||[];
 const changes=[];
 if(model)changes.push('switching models');
 if(omitted.length)changes.push('omitting a row');
 if(changes.length)return ['risk','The interval’s inclusion of no effect changes after '+changes.join(' or ')+'.',
  (model?'Fixed and random effects give different conclusions. ':'')+
  (omitted.length?omitted.length+' of '+p.omissions.length+' omissions change the interval status. ':'')+
  'The published numbers reproduce. This result is sensitive to the analysis choices.'];
 return ['match','The estimate and interval reproduce within rounding.',
  p.omissions?'No tested omission'+(p.comparison?' or model switch':'')+' changed the interval status.':'The printed group summaries reproduce this row. Bias and trial quality were outside this calculation.'];
}
function assess(p){
 if(p.metric)return trialFinding(p);
 const notice=p.notices||p.linked_notices||'';
 if(p.status==='retracted'||/Retraction in|Retractedand republished/i.test(notice)){
  const replaced=/republished/i.test(notice);
  return ['risk',replaced?'The original was retracted and replaced.':'A retraction or withdrawal applies to this record.',replaced?'Use the replacement and check which version later articles cited.':'Exclude the withdrawn version from evidence summaries. Check the linked notice for the reason.'];
 }
 if(p.status==='notice'||/Retraction of|Expression of concern for/i.test(notice))
  return ['none','This record is a publication notice.','Check the linked article to see which findings the notice affects.'];
 if(judgments[p.pmid])return judgments[p.pmid];
 if(p.citationIssue&&!p.flags){
  const c=p.citationIssue;
  return ['verify','A citation differs from the original study at rank '+c.rank+'.',c.note+' This concerns a supporting claim.'];
 }
 if(p.cross&&['21463041','21451498','31658722','26379533'].includes(p.pmid))
  return ['verify','The unadjusted test crosses .05, but the study used a different method.','The simple recalculation cannot establish that the published conclusion changes.'];
 if(p.cross)return ['verify','A recalculated p-value crosses .05.', 'The ordinary unadjusted test changes the statistical conclusion. Verify the model and any adjustments before interpreting this as an error.'];
 if(p.flags){
  const example=p.tests?.find(t=>t[4]==='review');
  const kind=example?.[1]||'';
  const issue=kind==='exp(B)'?'An odds ratio differs from the exponentiated coefficient.':
   kind.startsWith('p:')?'A reported probability differs from the standard test.':
   p.tests?'An estimate appears outside its printed limits.':'Some reported numbers failed a consistency check.';
  const print=example?.[2]||p.historical_tests?.find(row=>row[2].startsWith('review'))?.[1];
  if(!example&&print) return ['verify','Check the reported result “'+print.slice(0,115)+'”.','The screen found a mismatch. Verify the source and analysis method before interpreting its impact.'];
  return ['verify',issue,'Review the highlighted values against the source. Extraction, coding or statistical adjustments could explain the difference.'];
 }
 if(notice)return ['verify','A publication notice is linked to this record.','Verify the affected version and outcomes before relying on the result.'];
 if(p.insight&&p.source!=='metadata'){
  const sentences=p.insight.split(/(?<=[.!?]) (?=[A-Z])/);
  const last=sentences.at(-1);
  const line=/^(Compare|This |These |The companion|That |It |Their |They |The result |Both |For later|The comparison group|Independent replication|The distinction|Use, symptom|Age adjustment)/.test(last)?sentences[0]:last;
  return ['context',line,p.insight];
 }
 if(p.refs)return ['verify','Citing papers disagree on the title or year.','Check the identity of the source. This discrepancy concerns citation details.'];
 const count=p.tests?.length||p.historical_tests?.length;
 if(count)return ['match',p.abstract!==undefined?'The checked estimates fall within their printed intervals.':'The numerical screen found no discrepancy in the matched values.',
  'Only recognizable statistics were tested. These checks cannot rule out problems with design, bias or interpretation.'];
 const unavailable=p.status==='FileNotFoundError'||p.abstract==='0'||['metadata','citation','excluded'].includes(p.source);
 return ['none',unavailable?'No eligible text was available for this screen.':'No matching statistics were found for these checks.',
 'There is insufficient evidence here to judge whether a material issue exists.'];
}
function findingSummary(summary,p){
 const [level,line]=p.finding;
 const row=add(summary,'span');row.className='finding '+level;
 add(row,'b',labels[level]);add(row,'span',line);
 if(p.citationCheck?.label==='Citation mismatch')add(summary,'span','A later citation changes this finding.').className='citation-mismatch';
 if(p.citationIssue&&p.flags)add(summary,'span','A supporting citation also needs checking.').className='citation-mismatch';
}
function findingDetail(a,p){
 const [level,,why,source]=p.finding;
 const panel=add(a,'section');panel.className='impact '+level;
 add(panel,'b','What this means');
 add(panel,'p',why||descriptions[level]);
 if(source)link(panel,p.pmid==='25998281'?'Compare the separate cohort study':'Check the source','https://pmc.ncbi.nlm.nih.gov/articles/'+source);
 if(p.pmid==='38715980'||p.pmid==='16919409')link(panel,'Compare the indexed Zang abstract','https://pubmed.ncbi.nlm.nih.gov/16919409/');
 if(p.deepReview){
  const d=p.deepReview;
  add(panel,'p','Original evidence · '+d.scope+' · '+d.paragraphs+' linked paragraphs located automatically');
  link(panel,'Read the audit for rank '+p.rank,'https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TOP_100.md#rank-'+p.rank);
  if(d.scope==='Full text')link(panel,'Open original study',d.url);
  for(const [label,url] of d.extra)link(panel,label,url);
  if([47,78,83].includes(p.rank))link(panel,'Check the calculations','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TOP_100.md#what-we-recalculated');
 }
 if(p.rank<=14){
  const full=[3,7,11,13,14].includes(p.rank);
  add(panel,'p',full?'Deeper review · Original full text and selected tables checked.':'Deeper review · Original abstract checked. See the report for supporting studies and access limits.');
  link(panel,'Read the evidence and calculations for rank '+p.rank,'https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/TOP_CITED.md#rank-'+p.rank);
  if(p.rank===6)link(panel,'Publisher correction record','https://doi.org/10.1016/j.braindev.2012.01.002');
  if(p.rank===7)link(panel,'Expanded genetic analysis','https://pmc.ncbi.nlm.nih.gov/articles/PMC10914347/');
 }
 if(p.citationCheck||p.citationIssue){
  const c=p.citationCheck||p.citationIssue;
  const section=add(panel,'section');
  section.className='citation-check';
  add(section,'b',p.citationCheck?'Later citation · '+c.label:'Supporting citation · Rank '+c.rank);
  if(p.citationCheck||!why.includes(c.note))add(section,'p',c.note);
  link(section,'Citing paper · '+c.citing_pmc,'https://pmc.ncbi.nlm.nih.gov/articles/'+c.citing_pmc+'/#'+c.rid);
  link(section,'Original record',c.source);
  link(section,'All 100 citation checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/CITATION_REVIEW.md');
 }
 if(p.insight&&(!why.includes(p.insight)))add(panel,'p',p.insight);
 if(['39418298','36746929','32210565','36061501','39424632'].includes(p.pmid))link(panel,'Review the imaging calculations','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/IMAGING_METRICS.md');
 if(p.pmid==='39424632')link(panel,'See the study-label experiment','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/OBSERVED_LABELS.md');
 if(p.pmid==='39424632')link(panel,'See the random-label experiment','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/RANDOM_LABELS.md');
 if(p.pmid==='39424632')link(panel,'Check scan availability and accuracy arithmetic','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/VOXELS.md');
 if(['39424632','33286662','33526765','34899414'].includes(p.pmid))link(panel,'Review the validation checks','https://github.com/orpheas/adhd-science-audit/blob/main/adhd/fulltext/VALIDATION.md');
 if(p.pmid==='25721181')link(panel,'Read the corrected Table 2','https://pmc.ncbi.nlm.nih.gov/articles/PMC4718926/');
 if(p.pmid==='16116936')link(panel,'Compare the publisher abstract','https://doi.org/10.1017/S003329170500499X');
 if(p.pmid==='19715181')link(panel,'Compare the randomized-trial review','https://pubmed.ncbi.nlm.nih.gov/27238063/');
 if(p.note&&p.pmid!=='27276220')add(panel,'p',p.note);
 const n=p.tests?.length||p.historical_tests?.length||0;
 if(!p.metric){
  const scope=p.tests?(p.status==='ok'?'Full text':'Index record'):p.source||(+p.abstract?'Abstract':'Index record');
  add(panel,'div',scope+' · '+n+' automated checks · '+p.flags+' flagged');
 }
}
let focus='all';
function focusRows(rows){
 const bar=el('focus');bar.replaceChildren();
 const counts={all:rows.length};
 for(const p of rows)counts[p.finding[0]]=(counts[p.finding[0]]||0)+1;
 for(const [key,name] of Object.entries({all:'All findings',...labels})){
  if(!counts[key]&&focus!==key&&key!=='all')continue;
  const btn=add(bar,'button',name+'  '+(counts[key]||0).toLocaleString('en-US'));
  btn.className=key;btn.setAttribute('aria-pressed',String(focus===key));
  btn.onclick=()=>{focus=key;start=0;draw();bar.querySelector('[aria-pressed=true]').focus({preventScroll:true})};
 }
 el('meaning').textContent=descriptions[focus]||'Potentially material findings could change how you use a result. Verification flags are unresolved. Matched checks cover only the numbers tested.';
 return focus==='all'?rows:rows.filter(p=>p.finding[0]===focus);
}
for(const p of [...reviews,...earlier,...data,...plots])p.finding=assess(p);
