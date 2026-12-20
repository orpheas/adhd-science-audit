"""Refresh a compact provenance record from the registries and Europe PMC."""
import json
from urllib.parse import urlencode
from urllib.request import urlopen


def get(url):
    with urlopen(url, timeout=45) as response:
        return json.load(response)


def summarize(study):
    p = study["protocolSection"]
    info = p["identificationModule"]
    status = p["statusModule"]
    result = dict(title=info["briefTitle"], protocol=info["orgStudyIdInfo"]["id"],
                  enrollment=p["designModule"]["enrollmentInfo"],
                  first_post=status["studyFirstPostDateStruct"],
                  completion=status["completionDateStruct"],
                  results_pmids=[r.get("pmid") for r in p.get("referencesModule", {}).get("references", [])
                                 if r.get("type") == "RESULT"])
    if info["nctId"] == "NCT00763971":
        data = study["resultsSection"]
        flow = data["participantFlowModule"]
        result["flow"] = {m["type"]: {x["groupId"]: x["numSubjects"] for x in m["achievements"]}
                          for m in flow["periods"][0]["milestones"]}
        result["arms"] = {g["id"]: g["title"] for g in flow["groups"]}
        result["primary"] = next(m for m in data["outcomeMeasuresModule"]["outcomeMeasures"]
                                 if m["type"] == "PRIMARY")
    return result


if __name__ == "__main__":
    ids = ["NCT00248092", "NCT00556296", "NCT00763971", "NCT00334880", "NCT00246220"]
    trials = {key: summarize(get("https://clinicaltrials.gov/api/v2/studies/" + key)) for key in ids}
    pmids = ["30097390", "17577466", "23332456", "19012818", "18206857"]
    query = "SRC:MED AND (" + " OR ".join("EXT_ID:" + p for p in pmids) + ")"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(
        dict(query=query, format="json", resultType="core"))
    papers = {r["pmid"]: dict(title=r["title"], doi=r.get("doi"),
                              notices=r.get("commentCorrectionList", {}))
              for r in get(url)["resultList"]["result"]}
    if set(papers) != set(pmids):
        raise ValueError("Incomplete publication search")
    print(json.dumps(dict(trials=trials, papers=papers), indent=2, sort_keys=True))
