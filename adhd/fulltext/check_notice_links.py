"""Print linked metadata for manual adjudication. Fail on missing or mismatched records."""
import json
import urllib.request
import xml.etree.ElementTree as ET


def fetch(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def check(pmid, doi):
    xml = ET.fromstring(fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id='+pmid+'&retmode=xml'))
    core = json.loads(fetch('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:'+pmid+'%20AND%20SRC:MED&format=json&resultType=core'))['resultList']['result'][0]
    cr = json.loads(fetch('https://api.crossref.org/works/'+doi))['message']
    if (xml.findtext('.//MedlineCitation/PMID') != pmid or core['pmid'] != pmid
            or core['doi'].lower() != doi.lower() or cr['DOI'].lower() != doi.lower()):
        raise ValueError('Unexpected notice record')
    print(pmid, 'PubMed', [(x.get('RefType'), x.findtext('PMID')) for x in xml.iter('CommentsCorrections')])
    print(pmid, 'Europe PMC', [(x['type'], x.get('id')) for x in core.get('commentCorrectionList', {}).get('commentCorrection', [])])
    print(pmid, 'Crossref', {k:cr[k] for k in ('update-to','updated-by','relation') if cr.get(k)})


if __name__ == '__main__':
    check('29033005', '10.1016/S2215-0366(17)30167-0')
    check('23872284', '10.1016/j.cpr.2013.06.001')
    check('15689731', '10.1097/00004583-200502000-00010')
    check('16919409', '10.1016/j.braindev.2006.07.002')
    check('15841682', '10.1017/S0033291704002892')
    check('11581465', '10.1542/peds.108.4.1033')
    check('17768285', '10.1001/archpedi.161.9.857')
    check('9000892', '10.1037/0033-2909.121.1.65')
    check('29705926', '10.1007/s10802-018-0438-2')
    check('36561637', '10.3389/fpsyt.2022.1034722')
    check('17541055', '10.1176/ajp.2007.164.6.942')
