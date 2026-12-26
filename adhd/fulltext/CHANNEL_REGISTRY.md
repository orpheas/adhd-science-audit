# When did researchers choose the frontal measurement?

**WHO classifies all four positive methylphenidate and atomoxetine trials as retrospectively registered.** Each primary outcome lists frontal activation. None identifies right channel 10, the specific measurement used in all four reports. The [statistical sensitivity checks](FRONTAL.md) still hold with the channel fixed. The records leave open how much discretion researchers had when selecting it.

We matched each report to the trial identifier it cites. The five studies here come from the go/no-go and oddball audits. They are a selected set, so their results cannot estimate how registration timing affects ADHD research generally.

## What was public and when?

Dates use year-month-day. Each UMIN link leads to the Japanese registry’s English record. The WHO links show the prospective registration field.

| Medication and task | Listed start | UMIN registered | WHO registration | Days after start | WHO prospective |
|---|---|---|---|---:|---|
| [Methylphenidate, go/no-go](https://center6.umin.ac.jp/cgi-open-bin/ctr_e/ctr_view.cgi?recptno=R000007429) | 2011-07-01 | 2011-09-02 | 2011-09-05 | 66 | [No](https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-UMIN000006277) |
| [Atomoxetine, go/no-go](https://center6.umin.ac.jp/cgi-open-bin/ctr_e/ctr_view.cgi?recptno=R000008983) | 2012-04-01 | 2012-04-20 | 2012-07-01 | 91 | [No](https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-UMIN000007799) |
| [Methylphenidate, oddball](https://center6.umin.ac.jp/cgi-open-bin/ctr_e/ctr_view.cgi?recptno=R000010374) | 2012-08-05 | 2012-08-31 | 2012-09-10 | 36 | [No](https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-UMIN000008831) |
| [Atomoxetine, oddball](https://center6.umin.ac.jp/cgi-open-bin/ctr_e/ctr_view.cgi?recptno=R000016345) | 2014-04-01 | 2014-05-22 | 2014-06-01 | 61 | [No](https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-UMIN000014036) |
| [Guanfacine XR, go/no-go](https://jrct.mhlw.go.jp/latest-detail/jRCTs031190060) | 2019-12-27 | Separate registry | 2019-07-24 | −156 | [Yes](https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-jRCTs031190060) |

WHO’s first enrollment dates match UMIN’s **anticipated** start dates. Actual first visits were not independently verified. WHO’s registration dates match UMIN’s public disclosure dates. Even UMIN’s earlier administrative registration dates fall 19–63 days after the listed starts. Three UMIN records give protocol fixation dates before the listed start. An earlier internal plan is therefore possible. These current records cannot establish when investigators first looked at the data or whether they changed outcomes after doing so.

## How each report selected the signal

- **[Methylphenidate, go/no-go](https://pmc.ncbi.nlm.nih.gov/articles/PMC3757725/).** The authors screened healthy controls and retained right channel 10 after correction. Choosing a location with a separate group limits the risk of picking it because it showed a large drug effect in the children with ADHD.
- **[Atomoxetine, go/no-go](https://pmc.ncbi.nlm.nih.gov/articles/PMC4215398/).** The methods and supplement describe screening controls. The results also describe screening ADHD conditions. The registry names frontal oxygenated hemoglobin. Its intervention section specifies **four days of washout** before each treatment. The paper explicitly reports **two days** before each session. The record lists its last modification on 2012-04-20. A dated amendment or visit log could establish which schedule was used. The discrepancy alone cannot establish residual drug effects.
- **[Methylphenidate, oddball](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#sec3.2).** Controls showed significant activation in channels 10 and 22. The authors describe significant activation only at channel 10 after medication in children with ADHD and then retain that channel. The post-medication signal also enters the drug-versus-placebo test. This overlap raises the clearest selection concern. As a sensitivity check, multiplying the [paired p of .00369](oddball_tests.csv) by two for the control-selected candidates gives .00738. That calculation cannot address every possible analysis choice.
- **[Atomoxetine, oddball](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478726/#sec2.6).** The methods identify channels 10 and 22 using earlier work. The registered primary outcome names the frontal area. It does not specify the parietal site. The [parietal result](ATOMOXETINE.md) is particularly sensitive to the pre-dose difference and correction across the two sites.
- **[Guanfacine XR, go/no-go](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790846/#T3).** The prospectively registered trial’s current primary outcome explicitly identifies channel 10. The paper and registry results agree that the primary test was nonsignificant (paper p = .923). The detailed registry results and paper both say the exploratory channel 18 finding failed correction across channels. The target was 40, with 12 children studied and 11 contributing to the primary analysis. The authors describe pandemic recruitment difficulties. This small study of a different drug cannot refute the earlier findings.

## Which outcomes received less attention?

The two methylphenidate records and the atomoxetine oddball record list oxygenated, deoxygenated and total hemoglobin plus reaction time and percentage correct as primary measures. Their main drug comparison tables concentrate on oxygenated hemoglobin. The papers discuss or plot other signals, and the methylphenidate reports explain that deoxygenated hemoglobin did not yield significant channels in screening. Comparable paired estimates for all three signals are absent from those tables.

The [methylphenidate oddball paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC4478959/#t004) is especially informative. Neither registered behavioral measure reached .05 for target or standard trials. The two starred results involve reaction-time variability and wrong-button responses. Neither is listed separately as a primary measure. Both also [miss the methods’ .025 cutoff](ODDBALL.md) if that rule applies to these comparisons.

These differences limit confidence that the published findings constitute fully prespecified tests. They do not show fabrication, establish selective suppression or invalidate the observed measurements.

## Reproduction

[Registry fields and source URLs](channel_registry.csv) · [Extraction code](channel_registry.py)

With Beautiful Soup 4 installed, run from this directory. The script checks identifiers, dates and primary outcome text across UMIN and WHO. It uses WHO for guanfacine. Interpretation of channel selection and the washout comparison came from reading the documents. The live records can change.

```sh
d=$(mktemp -d)
for pair in 006277:000007429 007799:000008983 008831:000010374 014036:000016345; do
  key=${pair%:*}
  curl -fsSL "https://center6.umin.ac.jp/cgi-open-bin/ctr_e/ctr_view.cgi?recptno=R${pair#*:}" -o "$d/umin$key.html"
  curl -fsSL "https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-UMIN000$key" -o "$d/who$key.html"
done
curl -fsSL 'https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-jRCTs031190060' -o "$d/whoG.html"
python channel_registry.py "$d"
python -m unittest test_channel_registry
```
