# Five reviews of dopamine PET and reward fMRI

**A three-region PET claim needs qualification.** In Wang’s study, just one region showed a significant within-group change. The two other regions showed differences between groups at follow-up. Those tests answer different questions. A separate fMRI paper described bilateral interactions where only the left side cleared .05.

These targeted reviews use published summaries from papers with 64–331 citations in the repository snapshot. The papers and review may draw on overlapping data. We did not combine samples, authenticate images or rerun scan processing. The discrepancies do not establish manipulation.

## [Wang et al. · Dopamine transporters, Tables 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3655054/#pone-0063023-t003)

The abstract lists the caudate, putamen and ventral striatum alongside a 24% increase after 12 months of methylphenidate. Table 3 gives these binding potential means for 18 treated adults with ADHD and 11 untreated controls.

| Region | ADHD baseline → follow-up | Control baseline → follow-up | ADHD change minus control change | Within ADHD | Between groups at follow-up |
|---|---|---|---:|---|---|
| Caudate | .80 → .90 | .76 → .71 | +.15 | NS | .007 |
| Putamen | .95 → 1.05 | .88 → .88 | +.10 | NS | .005 |
| Ventral striatum | .79 → .96 | .80 → .89 | +.08 | .01 | NS |

NS means reported as nonsignificant. The authors used .017 for three regions. The differences in changes above are descriptive. Their uncertainty requires paired data or within-person covariances. Significance within one group and nonsignificance in another cannot establish a treatment-by-time interaction.

**The percentage needs its own uncertainty check.** The ventral striatum group means imply a 21.5% increase. Averaging individual percentage changes could yield 24%. The text calls 32% the standard error. If that means 32 percentage points, testing 24 against zero gives t = .75, p = .464. If 32 points were the standard deviation, p ≈ .0055. Neither exercise reproduces an ANOVA on untransformed binding values. Verify the spread label and the exact outcome tested before quoting a percentage for any region.

## [Furukawa et al. · Reward timing, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3935853/#pone-0089129-t002)

The text describes significant group × condition interactions in both ventral regions and the left dorsal striatum. With 14 ADHD and 15 control participants, all three reported F(1,27) values reproduce the table.

| Region | F | Recalculated p |
|---|---:|---:|
| Right ventral | 3.165 | .0865 |
| Left ventral | 8.526 | .0070 |
| Left dorsal | 6.934 | .0138 |

The table correctly marks the right ventral result as a trend. Both left-sided results also pass an illustrative .05/3 threshold. This check addresses the change between anticipation and delivery. A group contrast during delivery alone is a separate result.

## [Volkow et al. · Treatment response, Tables 1 and 4 and ROI results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3350870/)

**Timing matters for prediction.** In 20 adults, the significant ventral striatal associations used the intravenous methylphenidate challenge after long-term treatment. The baseline challenge did not show the same significant associations. The study therefore does not validate a pretreatment predictor.

From the printed correlations, two-sided Pearson tests give p = .00059 for inattention (r = .70), .02477 for hyperactivity (.50) and .01398 for total symptoms (.54). All fit the reported bounds. A sensitivity check across these three ratings at .0167 retains inattention and total symptoms. This narrow check excludes other regions and time points. The authors described the latter two associations as trends.

## [Volkow et al. · Motivation, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3010326/#T3)

For 45 ADHD participants and 41 controls pooled, the nucleus accumbens D2/D3 association with achievement (r = .27) gives p = .01193 versus <.01 printed. Even r = .275 gives .01039. The association still passes the authors’ .05 threshold for their prespecified motivation hypothesis. The midbrain correlation of .36 gives .00066, consistent with <.0007. The questionnaire measures a proxy for motivation. These cross-sectional correlations do not establish a causal mechanism.

## [Plichta and Scheres · Reward anticipation meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989497/)

Both headline Z tests reproduce. For all tasks, d = .48 and Z = 3.97 give two-sided p ≈ .000072 and an approximate 95% interval of .24–.72. For the monetary incentive delay subset, d = .58 and Z = 4.13 give p ≈ .000036 and .30–.86. We inferred standard errors as d/Z under a normal approximation. The subset overlaps the full analysis. This verifies summary arithmetic without re-estimating study weights, heterogeneity or publication bias.

Run `python reward_imaging.py` and `python -m unittest test_reward_imaging` with SciPy. Inputs are manually transcribed from the linked PMC texts. Correlation checks assume complete cases and ordinary two-sided Pearson tests.
