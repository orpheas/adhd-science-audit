"""Only release top-100 findings with an original full text and a review locator."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent


def evidence():
    with (ROOT/'hundred_sources.csv').open() as f:
        sources = {r['rank']:r for r in csv.DictReader(f)}
    result = {}
    with (ROOT/'fulltext_evidence.csv').open() as f:
        for record in csv.DictReader(f):
            rank = record['rank']
            source = sources[rank]
            if (source['scope'] != 'Full text' or rank in result
                    or any(record[k]!=source[k] for k in ('pmid','source'))
                    or not record['section'] or len(record['sha256'])!=64):
                raise ValueError(f'Check original evidence for rank {rank}')
            result[rank] = record
    return result


FULL = evidence()
