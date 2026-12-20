"""Reproduce the MTA growth table screen from a saved extract or PMC XML."""
import argparse
import json
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET

from scipy.stats import f, t

HERE = Path(__file__).resolve().parent
URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC7021562.1/PMC7021562.1.xml"


def extract(xml):
    table = ET.fromstring(xml).find(".//table-wrap[@id='T2']")
    rows = []
    for tr in table.findall(".//tr"):
        cells = ["".join(c.itertext()).strip() for c in tr]
        if cells[0].startswith(("a.", "b.", "c.")):
            outcome = cells[0]
        elif len(cells) == 9 and cells[1].isdigit():
            for i, population in [(1, "ADHD"), (5, "ADHD + peers")]:
                if cells[i]:
                    rows.append([outcome, population, cells[0], *cells[i:i+4]])
    if len(rows) != 30:
        raise ValueError("Check layout of Table 2")
    return rows


def half_unit(s):
    return 0.5 * 10**(-len(s.partition(".")[2]))


def check(row):
    _, _, _, num, den, statistic, printed = row
    x, delta = float(statistic), half_unit(statistic)
    low, point, high = map(float, f.sf([x+delta, x, max(x-delta, 0)], int(num), int(den)))
    if printed.startswith("<"):
        compatible = low < float(printed[1:])
    else:
        p, unit = float(printed), half_unit(printed)
        compatible = low <= p+unit and high >= p-unit
    return dict(printed=row, p=point, p_range=[low, high], compatible=compatible)


def results(rows):
    checks = [check(row) for row in rows]
    return dict(growth_table_2=checks, flagged=sum(not c["compatible"] for c in checks),
                # Swanson et al., Table 3a. Only the cm column.
                height_cm_p_two_sided=[float(2*t.sf(x, 616)) for x in (2.47, 3.49, 2.08)],
                # Descriptive GPA means, Molina et al., Table 1
                gpa_range=round(max(2.70, 2.79, 2.83, 2.71)-min(2.70, 2.79, 2.83, 2.71), 2),
                # Jensen et al., 36-month abstract
                medication_gap_percentage_points=[91-14, 71-45])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Extract Table 2 from PMC")
    args = parser.parse_args()
    if args.refresh:
        with urlopen(URL, timeout=45) as response:
            print(json.dumps(extract(response.read()), indent=2))
    else:
        print(json.dumps(results(json.loads((HERE / "table.json").read_text())), indent=2))
