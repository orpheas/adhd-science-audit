"""Cross-check UMIN and WHO ICTRP dates and outcome scope for five fNIRS reports."""
from datetime import datetime
from pathlib import Path
import re
import sys
from caudate import write

TRIALS = {
    '3757725': 'UMIN000006277', '4215398': 'UMIN000007799',
    '4478959': 'UMIN000008831', '4478726': 'UMIN000014036',
    '10790846': 'jRCTs031190060'
}


def date(text):
    return datetime.strptime(text, '%Y/%m/%d' if len(text.split('/')[0])==4 else '%d/%m/%Y').date()


def read_records(folder):
    from bs4 import BeautifulSoup
    for pmc,trial in TRIALS.items():
        key = trial[-6:] if trial.startswith('UMIN') else 'G'
        who = BeautifulSoup((folder/f'who{key}.html').read_bytes(),'html.parser')
        def field(name):
            return ' '.join(who.find(id='DataList3_ctl01_'+name).text.split())
        assert field('TrialIDLabel') == 'JPRN-'+trial
        start = date(field('Date_enrollementLabel'))
        public = date(field('Date_registrationLabel'))
        outcome = ' '.join(who.find(id='DataList12_ctl01_Outcome_NameLabel').text.split())
        url = who.find(id='DataList3_ctl01_HyperLink12')['href']
        registered = fixed = modified = ''
        if key!='G':
            page = BeautifulSoup((folder/f'umin{key}.html').read_bytes(),'html.parser')
            parts = [' '.join(s.split()) for s in page.stripped_strings]
            assert trial in parts
            def calendar(label):
                i = parts.index(label,parts.index('Date of protocol fixation'))
                return date('/'.join(parts[i+1:i+7:2]))
            assert start == calendar('Anticipated trial start date')
            assert public == date(parts[parts.index('Date of disclosure of the study information')+1])
            registered = calendar('Registered date')
            fixed = calendar('Date of protocol fixation')
            modified = calendar('Last modified on')
            primary = ' '.join(parts[parts.index('Primary outcomes')+1:parts.index('Key secondary outcomes')])
            assert ''.join(primary.split()).lower()==''.join(outcome.split()).lower()
        yield dict(pmc=pmc, trial=trial, who_prospective=field('Label1'), start=start,
                   protocol_fixed=fixed, umin_registered=registered, who_registration=public,
                   days_after_start=(public-start).days, umin_modified=modified,
                   target=field('Target_sizeLabel'), frontal='frontal' in outcome.lower(),
                   channel10=bool(re.search(r'ch(?:annel)?\s*10\b',outcome,re.I)),
                   total_hb='total-hb' in outcome.lower(), task_accuracy='correct response' in outcome.lower(),
                   source=url, who='https://trialsearch.who.int/Trial2.aspx?TrialID=JPRN-'+trial)


if __name__ == '__main__':
    write('channel_registry.csv',read_records(Path(sys.argv[1])))
