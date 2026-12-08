"""Raw World Bank JSON -> tidy rows (one row per economy-indicator-year)."""

import json
from pathlib import Path


def parse_raw(raw_path: Path) -> list[dict]:
    """One World Bank raw file -> [{'economy','year','value'}, ...] sorted."""
    entries = json.loads(raw_path.read_text())
    rows = []
    for e in entries:
        if e.get("value") is None:
            continue
        rows.append({
            "economy": e["country"]["id"],
            "country_iso3": e["countryiso3code"],
            "year": int(e["date"]),
            "value": float(e["value"]),
        })
    rows.sort(key=lambda r: (r["country_iso3"], r["year"]))
    return rows


def transform_all(raw_dir: Path, indicators: dict[str, str]) -> dict[str, list[dict]]:
    return {ind: parse_raw(raw_dir / f"{ind}.json") for ind in indicators}
