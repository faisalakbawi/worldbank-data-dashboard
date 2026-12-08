"""Download indicator series from the World Bank API (no key, CC BY-4.0 data).

Raw JSON responses are cached in data/raw/ so the rest of the pipeline runs
offline and reproducibly.
"""

import json
import time
from pathlib import Path

import requests

from .indicators import ECONOMIES, INDICATORS, YEAR_END, YEAR_START

API = "https://api.worldbank.org/v2/country/{countries}/indicator/{indicator}"


def fetch_indicator(indicator: str, raw_dir: Path) -> Path:
    """Fetch (or reuse the cache of) one indicator for all economies."""
    out = raw_dir / f"{indicator}.json"
    if out.exists():
        return out
    countries = ";".join(ECONOMIES)
    url = API.format(countries=countries, indicator=indicator)
    r = requests.get(
        url,
        params={"format": "json", "per_page": 2000,
                "date": f"{YEAR_START}:{YEAR_END}"},
        timeout=30,
    )
    r.raise_for_status()
    payload = r.json()
    if not isinstance(payload, list) or len(payload) < 2:
        raise RuntimeError(f"unexpected World Bank response for {indicator}")
    out.write_text(json.dumps(payload[1], indent=1))
    time.sleep(0.5)  # be polite to the free API
    return out


def fetch_all(raw_dir: Path) -> list[Path]:
    return [fetch_indicator(ind, raw_dir) for ind in INDICATORS]
