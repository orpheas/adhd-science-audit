# Screening, treatment decisions and US survey evidence

These checks use the complete published articles in HTML transcription. Some two-column passages are interleaved. We checked row labels, units, totals and surrounding prose before using numbers. The [evidence register](fulltext_evidence.csv) records the source snapshots. No new discrepancy has undergone independent cross-model confirmation.

## Rank 4 · Why 97.9% accuracy can coexist with missing nearly a third of cases

[Kessler et al., pp. 245–256](https://www.academia.edu/70257729/The_World_Health_Organization_Adult_ADHD_Self_Report_Scale_ASRS_a_short_screening_scale_for_use_in_the_general_population)

**The six-question ASRS detected 68.7% of clinician-classified cases in this calibration sample.** The 97.9% figure also counts people correctly classified as negative. The researchers oversampled adults with relevant symptoms and weighted the 154 respondents. Multiplying percentages by 154 cannot recover a raw confusion matrix.

The authors selected questions through stepwise regression and evaluated scoring rules on those data. For binary classifications the area under the ROC curve equals the average of sensitivity and specificity. Tables 2–4 give (56.3 + 98.3)/200 = .773 for the selected 18-item rule and (68.7 + 99.5)/200 = .841 for the six-item screen. The higher fitted regression AUC on page 251 is a different quantity. These calculations cannot determine how well the chosen rules generalize.

**Why rounding matters.** At 1% prevalence, using exactly 0.5% false positives gives 58.1% positive predictive value, compared with 56.8% in Table 4. Using sensitivity s = .687 and the reported diagnostic odds ratio D = 414.1, the implied false-positive rate is s / [D × (1 − s) + s] = .0052724. This rounds to 0.5%. The reconstructed rate accounts for all five entries without assuming an error.

| Hypothetical prevalence | Table 4, scores 4–6 | Recomputed |
|---:|---:|---:|
| 1% | 56.8% | 56.8% |
| 3% | 80.1% | 80.1% |
| 6% | 89.3% | 89.3% |
| 9% | 92.8% | 92.8% |
| 12% | 94.7% | 94.7% |

These are hypothetical population calculations using the same fitted rates. A later [gaming disorder study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8987425/) required positive WURS and ASRS results together. Kessler’s study evaluated the ASRS against clinical assessments and supplies no validation of that joint rule.

## Rank 68 · What the 2001 American Academy of Pediatrics guideline recommends

[Full guideline, pp. 1033–1044](https://www.academia.edu/100095535/Clinical_Practice_Guideline_Treatment_of_the_School_Aged_Child_With_Attention_Deficit_Hyperactivity_Disorder)

Recommendations 1–2 place care in a chronic management plan. They involve the clinician, parents, child and school in setting measurable goals. Recommendation 3 supports stimulant medication and/or behavioral therapy, grading their evidence good and fair respectively. Recommendations 4–5 call for reassessment if goals are missed and systematic follow-up. The [later citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9145110/) broadens that population-specific guidance to medical treatment generally.

The guideline distinguishes a response to systematically tried stimulants (at least 80%) from scores in the normal range (38% in the cited medication group). They have different definitions and evidence sources. Subtracting these rates cannot estimate relapse. The authors distinguish satisfaction with combined care from global symptom scales, on which a combined advantage was unclear. A [later practice parameter](TRAINING_AND_GUIDANCE.md) uses yet another symptom threshold. These reviews do not add independent trial participants. We did not have the full original MTA report at rank 8 to rerun its analyses. This is a review of historical guidance.

## Rank 93 · Rebuilding the US survey cohort

[Froehlich et al., pp. 857–864](https://www.academia.edu/29860704/Prevalence_Recognition_and_Treatment_of_Attention_Deficit_Hyperactivity_Disorder_in_a_National_Sample_of_US_Children)

We joined each public NHANES demographics file to its medical conditions file by participant ID and selected ages 8–15. The sample contains 2,087 children in 2001–02 and 1,820 in 2003–04, reproducing **3,907**. Restricting to examined participants would drop 108 children before assessing diagnostic availability. The public prior-diagnosis item MCQ060 has 326 yes, 3,571 no and 10 unknown responses. That question covers a previous professional diagnosis. The paper’s past-year DSM-IV classification requires a separate [restricted diagnostic interview](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2000/DataFiles/YDQA.htm). The [parent questionnaire](https://wwwn.cdc.gov/nchs/data/nhanes/public/1999/questionnaires/p-adhd_pastyear.pdf) distinguishes any medication from use most of the year in question 44.

The authors had diagnostic data for 3,082 children (78.88%). The 825 without data were younger on average and disproportionately from poorer households. The full-sample raw case fraction could range from 5.68% to 26.80% if none or all of these children met criteria. These extreme bounds describe missing information, not plausible estimates of national prevalence.

### Internal checks on Tables 1–5

Subtype counts add to 222 (95 + 72 + 55). The case counts by age (119 + 103) and sex (141 + 81) also add to 222. Counts by income total 217, consistent with the missing-data footnote. The sex-specific counts for prior diagnosis, any medication and consistent medication sum to 94, 79 and 65 respectively. The same totals follow from the age rows.

| Outcome | Published weighted | From sex groups | From age groups |
|---|---:|---:|---:|
| Past-year criteria | 8.7% | 8.66% | 8.69% |
| Prior diagnosis among cases | 47.9% | 48.00% | 48.24% |
| Any medication among cases | 38.8% | 38.75% | 38.98% |
| Medication most of the year among cases | 32.0% | 31.97% | 32.11% |

Each stratum contributes its weighted population share times its case prevalence. For the last three rows we normalized these contributions to sum to one before averaging the outcome rates. The small gaps can reflect rounded inputs or item-specific denominators. The raw fraction 222/3,082 = 7.20% omits survey weighting. We could not refit the adjusted models, recover the restricted outcomes or independently estimate design-based uncertainty.

### Secondary leads and detector ideas

Keep weighted and raw denominators separate. Before flagging predictive values, test rates consistent with the printed rounding and other published metrics. Distinguish item selection from independent validation. For guidelines, match endpoints, time points and source trials before comparing response rates.

### Reproduction

Run [survey_recheck.py](survey_recheck.py) with Python 3.10+ and pandas. Supply the directory containing the four CDC files listed below as the first argument. The output includes their hashes. No individual records are published. [Notice checks](check_notice_links.py) found no linked correction, retraction or expression of concern for these three papers in PubMed, Europe PMC or Crossref. PubMed links comments on [rank 4](https://pubmed.ncbi.nlm.nih.gov/16638887/) and [rank 68](https://pubmed.ncbi.nlm.nih.gov/14754970/).

```text
AUC 0.773 PPV % [25.1, 50.6, 67.9, 76.6, 81.9]
AUC 0.8410000000000001 PPV % [58.1, 81.0, 89.8, 93.1, 94.9]
implied false positive rate 0.005272436057322969
PPV % [56.8, 80.1, 89.3, 92.8, 94.7]
PPV at 1%, rounding bounds 0.557676685621446 0.6067961165048544
weighted % [8.664, 48.003, 38.747, 31.966]
weighted % [8.688, 48.237, 38.98, 32.105]
observed % [78.88, 7.2, 42.34, 35.59, 29.28]
sample extremes % 5.682109035065268 26.798054773483493
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/DEMO_B.xpt 6458dc2307cee244ab6ba26f70ec78c7b842ffc68e668bc43f0ab6b9737937d9
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2001/DataFiles/MCQ_B.xpt 6e31c8d78e1ab0d1aaa8f012411641d6b51bc9601c2237d999d0acdddd04de01
2001 2087
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/DEMO_C.xpt 2a2fdb88263337bfa06f0516bfb419631595f0a0ee88fb96069bed13d1857c6f
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/MCQ_C.xpt 42487737067c5dbdf533bb91b5f752d1fff1dfa9eed91c7ae54ab5e49b65b019
2003 1820
sample 3907 examined 3799
ever told {2.0: 3571, 1.0: 326, 9.0: 10}
```
