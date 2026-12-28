# How often ADHD is recorded and what reaction times can tell us

These are primary source checks under the [Science Audit review guidelines](https://github.com/marcusbuffett/science-audit/blob/a2d5bf9abd74e63a2b067ba18eef95c5c5b2ee90/AGENTS.md#4-non-negotiable-scientific--engineering-rules). Neither check establishes a conclusion-changing error. No independent review by a second model family has taken place. No anomaly is being promoted as confirmed.

## Rank 28 · Sayal and colleagues

The [accepted manuscript](https://kclpure.kcl.ac.uk/ws/files/101894088/ADHD_in_children_and_SAYAL_Publishedonline9October2017_GREEN_AAM.pdf) summarizes community estimates of 2.2% to 7.2%. Around 5% is a broad summary. Averaging the endpoints would ignore differences in case definitions, age and sampling.

| Appendix search | Screened | Full articles | Included |
|---|---:|---:|---:|
| Community prevalence | 511 | 29 | 7 reviews |
| Administrative prevalence | 2,897 | 126 | 55 reports |

Counting distinct entries in Tables 1–3 gives 25 US, 7 UK and 23 other reports, matching 55. We compared the rendered table on printed page 30 against the text extraction and counted identical repeated entries once. Different reports may also reuse one survey. These counts cannot establish 55 independent samples.

We traced the Visser row to [the full survey report, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4473855/). The 2011 estimates for US children aged 4–17 agree on three separate outcomes.

| Parent report | Review | Survey |
|---|---:|---:|
| Ever diagnosed | 11.0% | 11.0% |
| Current ADHD | 8.8% | 8.8% |
| Currently taking medication for ADHD | 6.1% | 6.1% |

The 2007 medication estimate of 4.8% also agrees. The increase was 1.3 percentage points using rounded values. The Fulton row uses ages 6–13 and reports 11.8% for 2011. Comparing that number directly with 11.0% would mix age bands.

## Rank 92 · Kofler and colleagues

The [full article](https://www.childrenslearningclinic.com/Publications/CLC_Kofler2013.pdf) reports greater variation in response times among participants with ADHD than among typically developing peers. We read every stem and leaf in Tables 3–6. The four comparisons overlap across 319 studies. For example, 48 treatment studies contributed 52 subsamples.

| Comparison | Effects | Negative / zero / positive | Equal-weight mean g | Median | Mean after dropping any one effect | Published adjusted g (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| Subtypes | 41 | 10 / 3 / 28 | 0.285 | 0.250 | 0.258 to 0.302 | 0.01 (−0.16 to 0.18) |
| Typically developing peers | 283 | 11 / 5 / 267 | 0.739 | 0.730 | 0.732 to 0.744 | 0.71 (0.65 to 0.78) |
| Other clinical groups | 71 | 16 / 4 / 51 | 0.250 | 0.360 | 0.237 to 0.270 | 0.14 (−0.02 to 0.29) |
| Treatment | 52 | 46 / 2 / 4 | −0.522 | −0.480 | −0.539 to −0.502 | −0.70 (−0.83 to −0.57) |

A negative treatment effect means less variability. No single displayed value determines the direction of the simple averages. These descriptive checks give each rounded value equal weight. The article uses random effects and adjustments for publication bias and measurement error. The plots and [supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0272735813000871-mmc1.pdf) do not provide a complete mapping of plotted values to study variances. We could not refit those models or inspect participant records.

**Sensitivity to adjustments.** Table 2 gives 0.71 before either adjustment for typical peers. Trim and fill reduces this to 0.57. The supplement reports 62 imputed comparisons, a sensitivity assumption about publication bias. Dividing by √(0.84 × 0.76) brings 0.57 back to 0.71. The same calculation reproduces all four doubly adjusted point estimates to two decimals. For clinical controls the reported interval already includes zero after trim and fill alone. A group difference against typical peers cannot tell us how well a test distinguishes ADHD from other conditions.

The reported age comparison gives Q = 11.42 on one degree of freedom, yielding p = 0.000727. The estimates for younger participants and adults are 0.76 and 0.46 respectively. This between-study comparison cannot show change within individuals over time.

## Secondary leads and detector ideas

Count table entries separately from unique reports and survey populations. Check PDF font-based subgroup assignments against the prose before interpreting a subgroup. As a sensitivity check, reallocating any one regular-face treatment leaf to the bold group to match the prose counts gives a simple stimulant-minus-other difference between −0.526 and −0.373. This does not identify a particular study or establish a coding error.

## Verification

Download the two linked articles as sayal.pdf and kofler.pdf. File hashes are in the [register](fulltext_evidence.csv). The supplement SHA-256 is `06bef01d132e03e1e76eebf14f3a499a2a8027eb508de0c85c8ab78cfd735b32`. Run with Python 3.10+, PyMuPDF and Poppler.

```sh
python prevalence_timing.py sayal.pdf kofler.pdf
python check_notice_links.py
```

[Calculation script](prevalence_timing.py) and [linked notice checks](check_notice_links.py). PubMed and Europe PMC linked records [29277205](https://pubmed.ncbi.nlm.nih.gov/29277205/) and [29941133](https://pubmed.ncbi.nlm.nih.gov/29941133/) for Sayal. Neither was tagged as a correction, expression of concern or retraction. No such links appeared for Kofler or in either Crossref record. These checks cover indexed links only.

### Verification output

```text
30 32 28 25
33 33 7 7
34 35 23 23
3 41 10 3 0.285 0.250 0.258 0.302
4 283 11 5 0.739 0.730 0.732 0.744
5 71 16 4 0.250 0.360 0.237 0.270
6 52 46 2 -0.522 -0.480 -0.539 -0.502
bold 40 38 1 -0.624 -0.555 -0.640 -0.601
regular 12 8 1 -0.182 -0.155 -0.228 -0.107
contrast bounds -0.526 -0.373
reliability 0.24 0.89 0.3 -0.64
reliability 0.01 0.71 0.14 -0.7
age Q p 0.000727
```
