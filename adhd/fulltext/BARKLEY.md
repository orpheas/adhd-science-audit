# Rank 1 · Must inhibition problems come first in ADHD?

[Russell A. Barkley, Psychological Bulletin 121 (1997), 65–94](https://doi.org/10.1037/0033-2909.121.1.65) · [Calculations](barkley.py) · [Full-text register](fulltext_evidence.csv)

**The strongest challenge concerns the order of the problems.** A later study found children with impaired working memory who did not meet its threshold for impaired inhibition. Even after allowing for the presentations Barkley excluded, at least 11 children in the study fit this pattern. The finding challenges a strict interpretation based on test scores. It cannot settle which difficulty developed first.

## What the original paper claims

The supplied PDF covers all 30 pages, including references. This is a theory paper and narrative review. Its Figure 1 is a model diagram. There is no new participant dataset or set of brain scans to authenticate.

* **Scope, p. 67.** Barkley applies the model to the combined and hyperactive-impulsive types. He explicitly excludes predominantly inattentive ADHD. Modern diagnostic presentations offer an approximate comparison.
* **Mechanism, pp. 67–68 and 73–74.** Inhibiting an initial response, stopping an ongoing action and resisting interference can create time for self-directed action. Barkley describes inhibition as enabling the executive processes and allows feedback from internal speech to self-control.
* **Prediction, p. 67.** Improving inhibition should improve working memory, regulation of emotion and motivation, internal speech, and the ability to break down and recombine behavior. The model also predicts better motor control.
* **Evidence, pp. 85–86.** Barkley acknowledges thinner evidence for internal speech and recombining behavior, uncertainty about developmental sequence, small samples and potential confounding by coexisting disorders.

On p. 76 Barkley counts 8 of 13 earlier Wisconsin Card Sorting Test studies and 4 of 6 additional studies reporting differences. The arithmetic gives 12 of 19. These counts give small and large studies equal weight and say little about effect magnitude. They also cannot establish that impaired inhibition produced the other difficulties. We checked the tally as printed. We did not independently verify every underlying study.

## Later check 1 · Can the inattentive group explain the entire exception?

[Kofler et al., Executive Functioning Heterogeneity in Pediatric ADHD](https://pmc.ncbi.nlm.nih.gov/articles/PMC6204311/) · [Published Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/81d2/6204311/a22464451af5/nihms983929f1.jpg)

The full study reports 55 children with ADHD, including 39 combined, 2 hyperactive-impulsive and 14 inattentive. The authors classified impairments using a reliability-based cutoff. We enumerated the integer counts compatible with rounding each plotted percentage to the nearest whole percent.

| Exclusive region in Figure 1 | Plotted | Reconstructed children |
|---|---:|---:|
| Working memory alone | 35% | 19 |
| Inhibition alone | 4% | 2 |
| Shifting alone | 16% | 9 |
| Working memory and inhibition only | 13% | 7 |
| Working memory and shifting only | 11% | 6 |
| Inhibition and shifting only | 7% | 4 |
| All three | 4% | 2 |
| None | 11% | 6 |

The only compatible allocation reproduces all three domain totals (34, 15 and 21) and the reported 49 children with any impairment. Of the 34 with working memory impairment, **19 + 6 = 25** did not meet the inhibition cutoff. At most 14 of those 25 could be from the inattentive group. That leaves **11 to 25 of the 41** children in the other two presentations. This is a bound inferred from the published margins. It is neither an observed subgroup rate nor a population estimate.

The inhibition tasks assessed stopping and withholding responses. They do not cover every form of interference control. The authors also constructed uncorrelated component scores in the main analysis. Letting scores correlate still classified 84% as impaired in at least one domain, but that overall percentage cannot reproduce the overlap above. Thresholds can miss subtler difficulties. A single assessment cannot rule out earlier developmental effects.

## Later check 2 · Does training inhibition improve emotional regulation more than training working memory?

[Randomized active-comparator trial, Tables 1 and 3 and primary analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC9763728/)

We subtracted post-treatment means from baseline means. Positive numbers indicate improvement in raw rating points.

| Outcome | Inhibition training (50) | Central executive training (44) | Difference in improvement |
|---|---:|---:|---:|
| Parent emotional self-control | 3.26 | 2.35 | +0.91 |
| Teacher emotional self-control | 3.33 | 2.97 | +0.36 |
| Parent negative emotionality | 2.29 | 1.54 | +0.75 |
| Teacher negative emotionality | 1.29 | 1.60 | −0.31 |

The authors report treatment-by-time p values of .32 for parents and .98 for teachers. Neither comparison establishes an advantage specific to inhibition training. Participants included 30 with inattentive ADHD. Both arms trained actively, and enrollment favored working memory difficulties. The model does not require superiority over another active intervention. This trial leaves the causal pathway unresolved. We cannot refit repeated-measures models from means alone.

## Citation and verification

The [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8170979/#CR73) accurately presents the three inhibition processes as Barkley’s proposal. Extending them to a personality construct is a further interpretation.

Run `python barkley.py` and `python -m unittest test_barkley` to reproduce the counts, bounds and raw contrasts. The inputs come from the pages and tables linked above. The [notice checks](check_notice_links.py) returned no linked correction, expression of concern or retraction for the three records in PubMed, Europe PMC or Crossref. The supplied PDF remains private. No independent second-model review has confirmed an anomaly.

### Secondary leads and detector ideas

The rounded regions sum to 101%. Their reconstructed counts sum to exactly 55. Test feasible integer counts before flagging a diagram. Keep the study’s entire sample distinct from the subgroup covered by a theory.
