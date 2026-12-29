# Working memory, clinical guidance and symptom persistence

## Rank 62 · Do the plotted child outcomes reproduce the training effects?

[Klingberg, Forssberg and Westerberg (2002), pp. 782–787](https://www.klingberglab.se/pub/TrainingWMChildrenADHD.pdf) · [Figure 1 data and calculations](training_pilot.py)

The lab PDF is the 2002 pilot. Another listing links this file to a 2005 randomized trial. The title, byline, year, journal and page range identify rank 62. We obtained the separate 2005 trial from a different file on the same lab website.

The pilot compares seven children per arm. The adaptive group trained for at least 20 minutes per day and the low-dose group for under ten. The authors describe blinding. We could not verify random assignment from the methods. Two technical failures in the adaptive group left five children with movement measurements. The separate four-adult experiment does not add to the child sample.

We read the individual changes from Figure 1. Scores in the first two panels fall on discrete grid positions. Head movement counts are approximate, digitized against the plotted axis. Points cannot be matched across panels.

| Change after training | Adaptive mean | Low-dose mean | One-sided pooled t, p | Two-sided Welch, p | Absolute difference permutation, p |
|---|---:|---:|---:|---:|---:|
| Span board, both directions summed | +3.93 | +0.79 | .00149 | .00546 | 14/3432 |
| Raven matrices | +6.86 | +0.57 | .00125 | .00381 | 14/3432 |
| Head movements | −685 | +385 | .000077 | .000132 | 1/792 |

Halving the span scores to average directions gives +1.96 and +0.39, matching Table 1. The text reports a between-group span p below .0001. The plotted changes support the table’s .001 after rounding. Table 1 also supports a large difference in movement counts (−686 versus +385). The authors’ 74% reduction need not equal the 68.5% decline calculated from group means. A mean of individual percentages can differ from a ratio of means. The paired baseline counts needed to check that percentage are unavailable.

The permutation test enumerates every reassignment at the observed group sizes, assuming exchangeability. Unequal group sizes make the absolute difference distribution asymmetric here. The Welch check allows unequal variances. All three plotted contrasts survive both alternatives at .05. These analyses cover selected outcomes. They cannot separate the effects of training duration and adaptivity or establish lasting benefit in daily life.

## Rank 21 · What did the 2007 practice parameter recommend?

[AACAP full parameter](https://www.aacap.org/App_Themes/AACAP/docs/practice_parameters/jaacap_adhd_2007.pdf), pp. 895–896, 912–913 and Recommendations 10–13.

The parameter used an English-language search covering 1996–2006 and prioritized selected reviews and recent studies. The 60–85% figure refers to meeting diagnostic criteria during adolescence. The next paragraph separately discusses uncertainty about adult follow-up.

For the MTA trial, the authors distinguish continuous core symptom scores from a later binary definition of success. With a mean symptom rating at or below 1.0, they report 68% success under combined care versus 56% under medication management alone. This is a 12 percentage point difference, about 21% relative to medication management. Rounded rates alone cannot reproduce a significance test. This contrast does not contradict a nonsignificant difference in mean scores.

Recommendation 10 labels medication alone an **option** after a robust response with normalized functioning across academic, family and social settings. Recommendation 11 describes added psychosocial care for incomplete response, comorbidity or stress. The follow-up recommendations call for reassessing impairment and monitoring growth. This is a historical guideline. The original trial and secondary success analysis remain pending as independent reviews.

## Rank 34 · Is persistence the same as adult prevalence?

[Thapar and Cooper, accepted manuscript](https://orca.cardiff.ac.uk/id/eprint/78414/1/Thapar%20%20Cooper%202015%20Lancet%20ADHD%20review%20-%20final%20accepted%20manuscript.pdf), PDF pages 10, 21 and 33, references 26–27.

Box 1 describes a PubMed search from January 2010 through March 2015 with English-language selection and additional reviews and chapters. The authors explicitly used judgment to prioritize references. This seminar summarizes existing evidence.

The roughly 65% figure includes both persistent full ADHD and partial remission among childhood cases. Its cited source is rank 10, still pending full-text review. The separate 2.5% adult prevalence (95% interval 2.1–3.1%) agrees with the [rank 20 full article](https://doi.org/10.1192/bjp.bp.107.048827). These estimates come from different populations and cannot be derived from one another. The treatment section also distinguishes core symptoms from associated problems and functioning when interpreting combined therapy.

All three checks use complete original articles. The pilot calculations use published figure data. The reviews do not provide individual patient records.

## Rank 24 · Did the larger trial reproduce the pilot?

[Klingberg et al. (2005), pp. 177–186](https://www.klingberglab.se/pub/CompTrainWM.pdf) · [Calculations](training_trial.py) · [Source fingerprint](fulltext_evidence.csv)

**Children in the analysis recalled about one additional item after adaptive training.** This result held at three months. Lasting improvements in behavior and reasoning were less certain. The study involved unmedicated children aged 7–12 and compared adaptive training with practice at a fixed low difficulty.

### Primary outcome

The authors identified the untrained span-board task as primary. Table 3 controls for age, baseline score and days of training. We checked both visits independently with two-sided Welch tests on the unadjusted endpoint means and SDs from Table 2. Figure 2A shows adjusted means, so its points should differ from Table 2.

| Visit | Adaptive mean (SD), n | Comparison mean (SD), n | Raw difference (95% CI) | Two-sided p | Published adjusted difference |
|---|---|---|---|---:|---:|
| Baseline | 4.40 (0.95), 20 | 4.13 (0.75), 24 | +0.27 | — | — |
| After training | 5.22 (1.01), 20 | 4.28 (0.81), 24 | +0.94 (0.37 to 1.51) | .00186 | +0.79 |
| Three months | 5.31 (1.05), 18 | 4.35 (0.86), 24 | +0.96 (0.34 to 1.58) | .00338 | +0.78 |

Figure 1 and Table 1 show that 27 children were randomized to adaptive training and 26 to comparison. Three withdrew from adaptive training. Four more in that arm and two controls fell short of the compliance threshold. The authors report a separate analysis including all 50 children assessed after training. They give a significance threshold without the means required to repeat it.

By three months, 18/27 versus 24/26 contributed to the main comparison (two-sided Fisher p = .0394). This contrast combines exclusions and missing visits. It cannot determine why children were absent. If the two excluded controls averaged 4.35, the nine excluded adaptive participants would need to average **2.43** to erase the raw follow-up difference. This solves (18 × 5.31 + 9 × x) / 27 = 4.35. It describes a possible missing-data scenario. We do not know those scores. A smaller difference could already lose statistical significance.

### How much did the result generalize?

The authors justified one-sided tests using the pilot. As a sensitivity analysis we doubled the printed directional p values for benefits and applied Holm correction separately within each family across both visits. These are our groupings, and the published p values are rounded.

| Family | Tests | Results below .05 after adjustment |
|---|---:|---|
| Span board | 2 | Both visits, p ≈ .004 each |
| Digit span, Raven, Stroop time and accuracy | 8 | None, smallest p ≈ .064 for immediate Stroop accuracy |
| Parent inattention and hyperactivity | 4 | Immediate inattention only, p ≈ .016 |

Parent-rated inattention at three months has one-sided p = .04, about .08 two-sided even before multiplicity adjustment. Teachers and objective movement measures showed no significant benefit in the published models. Only 36 and 37 parent observations entered the respective models. Treating the trial as evidence for broad, durable behavior change goes beyond those results.

### Verification and limits

Run `python training_trial.py` with SciPy to reproduce the table, retention tests and missing-score thresholds. The post-training retention p is .14153 and its tipping mean is 1.59429. Participant data and covariance matrices were unavailable, so we could not refit the adjusted models. The authors disclosed stock ownership and consulting relationships with Cogmed.

[Notice checks](check_notice_links.py) returned no linked correction, retraction or expression of concern in PubMed, Europe PMC or Crossref. Crossref links a [review](https://doi.org/10.3410/f.3039.460526). This is a primary audit without independent cross-model confirmation.

### Secondary leads and detector ideas

Distinguish counts randomized, assessed, compliant and included in each fitted model. Check table denominators against the flow diagram before pooling. Flag uncertain arm sizes for source review and avoid guessing replacements. Follow-up change scores cannot be reconstructed by subtracting group means when different children contribute at the two visits.
