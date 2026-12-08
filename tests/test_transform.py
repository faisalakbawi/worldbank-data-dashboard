import json
from pathlib import Path

from dashboard.transform import parse_raw


def _write(tmp_path: Path, entries) -> Path:
    p = tmp_path / "X.json"
    p.write_text(json.dumps(entries))
    return p


def test_parse_skips_nulls_and_sorts():
    p = _write(None or __import__("pathlib").Path("/tmp/wbtest"), [
        {"country": {"id": "IT", "value": "Italy"}, "countryiso3code": "ITA",
         "date": "2001", "value": "2.5"},
        {"country": {"id": "IT", "value": "Italy"}, "countryiso3code": "ITA",
         "date": "2000", "value": None},
        {"country": {"id": "IT", "value": "Italy"}, "countryiso3code": "ITA",
         "date": "2000", "value": "1.5"},
    ])
    rows = parse_raw(p)
    assert len(rows) == 2
    assert rows[0]["year"] == 2000 and rows[0]["value"] == 1.5
    assert rows[1]["value"] == 2.5


def test_parse_empty_file():
    p = _write(__import__("pathlib").Path("/tmp/wbtest"), [])
    assert parse_raw(p) == []
