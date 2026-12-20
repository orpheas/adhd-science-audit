"""Recheck inline statistics from a fixed PMC cohort or selected PMC IDs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "python"))
from tools.verifiers.statcheck import scan_text


def scan(xml, pmcid):
    root = ET.fromstring(xml)
    meta = root.find("./front/article-meta")
    if meta is None or meta.findtext("article-id[@pub-id-type='pmcid-ver']") != pmcid + ".1":
        raise ValueError("Unexpected PMC version")
    body = root.find("body")
    if body is None:
        raise ValueError("Missing body")
    # Keep paragraph boundaries. Never join adjacent table cells into a statistic.
    for parent in body.iter():
        for child in list(parent):
            if child.tag in {"table-wrap", "fig", "supplementary-material"}:
                parent.remove(child)
    hits = []
    for i, paragraph in enumerate(body.iter("p"), 1):
        text = " ".join("".join(paragraph.itertext()).split())
        hits.extend(scan_text(text, f"body paragraph {i}"))
    return hits


def run(record, cache):
    key = record["pmcid"]
    if not re.fullmatch(r"PMC[0-9]+", key):
        raise ValueError("Invalid PMCID")
    path = cache / (key + ".xml")
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}.1/{key}.1.xml"
    if path.exists():
        xml = path.read_bytes()
    else:
        with urlopen(url, timeout=45) as response:
            xml = response.read()
    hits = scan(xml, key)
    for hit in hits:
        hit.pop("context", None)  # Keep the matched statistic without surrounding article prose.
    if not path.exists():
        path.write_bytes(xml)
    return dict(record, source=url, sha256=hashlib.sha256(xml).hexdigest(),
                checks=hits, review=sum(not h["consistent_two_tailed"] for h in hits))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--cache", type=Path, default=HERE / "cache")
    args = parser.parse_args()
    args.cache.mkdir(exist_ok=True, parents=True)
    records = [{"pmcid": k} for k in args.ids] or json.loads((HERE / "pilot.json").read_text())
    results = []
    for record in records:
        try:
            results.append(run(record, args.cache))
        except (ValueError, OSError, ET.ParseError) as error:
            results.append(dict(record, error=str(error)))
    print(json.dumps(results, indent=2, ensure_ascii=False, allow_nan=False))
    return int(any("error" in r for r in results))


if __name__ == "__main__":
    sys.exit(main())
