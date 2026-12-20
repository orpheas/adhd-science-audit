# ADHD drug trials across sponsors and age groups

**239 completed randomized trials met the main screen.** Industry led 149 (62%). We found posted registry results for 139 trials and at least one potential paper link for 153. For 43, neither automated route worked. At least one of those 43 has a published article. The data cannot tell us how many trials went unpublished.

[All trial records](trials.csv) · [Counts by age, era and sponsor](summary.txt) · [Statistical comparisons](comparisons.txt)

## How visible were results?

| Lead sponsor | Trials | Registry results | Any potential paper link | Neither |
|---|---:|---:|---:|---:|
| Industry | 149 | 94 (63%) | 104 (70%) | 20 (13%) |
| Other | 90 | 45 (50%) | 49 (54%) | 23 (26%) |
| Overall | 239 | 139 (58%) | 153 (64%) | 43 (18%) |

Results and links overlap. Of the 239 trials, 96 had both, 43 only posted results, 57 only a link and 43 neither. Only 29 had a PMID specifically tagged RESULT. Adding DERIVED references raised that to 150. A separate Europe PMC search identified three more. A linked article may be a protocol, secondary analysis or other mention. Lead sponsor class does not capture all funding or author relationships.

Industry-led trials had more links in this sample (two-sided Fisher p = .0185) and more posted results (p = .0581). These exploratory, unadjusted comparisons cannot isolate sponsorship effects. Trial size, era, interventions and reporting requirements differ. Results posting varied from 38/96 for 2005–09 completions to 50/66 for 2010–14, 38/55 for 2015–19 and 13/22 for 2020–23. No legal compliance determination was attempted.

## Could statistical results affect visibility?

Only **94 of 239** had a classifiable primary-analysis p-value in the registry. Of the other 145, 100 had no posted results and 45 had results without a classifiable primary p-value.

| Registry screen | Any paper link | Restricted to trials with one reported p-value |
|---|---:|---:|
| At least one primary p < .05 | 63/77 (82%) | 38/46 (83%) |
| No identified primary p < .05 among classifiable values | 10/17 (59%) | 7/11 (64%) |
| Two-sided Fisher p | .0543 | .2185 |

The comparison is imprecise and conditional on reporting. Multiple tests give more opportunities to cross .05. A small p may represent harm, a dose contrast or another comparison. We did not code effect direction. These data cannot establish preferential publication of favorable results.

The current registry primary outcome names and posted primary result names matched in all 139 records with results. These fields may be synchronized when results are entered. Nineteen trials were first publicly posted after the recorded completion month. **Outcome switching remains unresolved** without the original protocol, amendment history and corresponding articles.

## Six systematic reviews in context

These are overlapping bodies of evidence. We read indexed abstracts and did not add their trial counts or repool effects.

| Review | Scope | What matters for interpretation |
|---|---|---|
| [Storebø et al., 2025](https://pubmed.ncbi.nlm.nih.gov/41342306/) | 212 pediatric methylphenidate trials | 86 partly or fully industry-funded. Mean treatment lasted 28.8 days. Only 165 trials contributed usable data. Teacher-rated symptoms favored medication (SMD −0.74, 95% CI −0.88 to −0.61, 21 trials), with very low certainty. Nonserious adverse events were more common (RR 1.23, 95% CI 1.11–1.37). |
| [Punja et al., 2016](https://pubmed.ncbi.nlm.nih.gov/26844979/) | 23 pediatric amphetamine trials | Parent, teacher and clinician ratings favored medication. Low or very low certainty. More participants reported an adverse event (RR 1.30, 95% CI 1.18–1.44, six studies). |
| [Boesen et al., 2022](https://pubmed.ncbi.nlm.nih.gov/35201607/) | 24 adult extended-release methylphenidate trials | 12 industry-sponsored trials enrolled 76% of participants. Four more had industry involvement. Small quality-of-life benefit, very low certainty. |
| [Castells et al., 2018](https://pubmed.ncbi.nlm.nih.gov/30091808/) | 19 adult amphetamine studies | 16 industry-funded. Mean study length 5.3 weeks. No study had low risk of bias in every domain. |
| [Cortese et al., 2018](https://pubmed.ncbi.nlm.nih.gov/30097390/) | 133 randomized trials across age groups | Short-term symptom benefit for multiple medications. See the [earlier audit](../medication/README.md) for individual trial checks. |
| [Ostinelli et al., 2025](https://pubmed.ncbi.nlm.nih.gov/39701638/) | 113 adult trials including 63 pharmacological trials | At 12 weeks, stimulants and atomoxetine improved core symptoms across clinician and self ratings. Quality-of-life benefit remained unclear. |

Short-term symptom improvement recurs across reviews. Confidence is lower for sustained improvements in daily functioning. Trial duration, missing data and possible unblinding matter even when the arithmetic is correct. The review populations and definitions of industry involvement differ from the registry screen.

## Methods and checks

We retrieved all 328 [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) matches on 2026-12-20 using the [saved query](fetch.py). We selected completed randomized interventional studies with at least one drug intervention and study completion in 2005–2023. We required treatment purpose and ADHD, attention deficit with hyperactivity, or hyperkinetic terminology in the condition field. This gave 266 trials. Because some included healthy-volunteer or abuse-liability research, we also required ADHD, attention deficit or hyperkinetic wording in the brief title for the main analysis. The wider set yielded similar rates of posting (158/266, 59%) and linking (169/266, 64%). Screening decisions were exploratory. The main set includes 135 child-only, 89 adult-only and 15 mixed-age registrations by age eligibility. It can include adjunctive therapies, comorbidities and investigational drugs and miss trials named by protocol code.

In the CSV, filter included = 1 for the main sample, broad = 1 for the wider sample. Each NCT ID counts once. For manual follow-up filter included = 1, posted = 0 and linked = 0. We searched Europe PMC MED records for literal NCT IDs in titles and abstracts. As a validation check, [Cortese appendix p238](https://pmc-oa-opendata.s3.amazonaws.com/PMC6109107.1/mmc1.pdf) links [NCT00315276](https://clinicaltrials.gov/study/NCT00315276) to [Arnold et al.](https://pubmed.ncbi.nlm.nih.gov/22617860/) despite no automatic link. The aggregate screen retains that miss to make detection performance transparent.

Run offline with Python 3.12 and SciPy 1.17.0 from this folder.

```sh
python cohort.py | diff -u summary.txt -
python comparisons.py | diff -u comparisons.txt -
python -m unittest discover
```

To update the live sources in a working copy, run the following. Registry edits and new papers can change counts. The snapshot test fixes the original sample size.

```sh
python fetch.py
python search.py iso.json > mentions.json
python cohort.py iso.json > summary.txt
python comparisons.py > comparisons.txt
```
