"""End-to-end: fetch (cached) -> transform -> metrics -> charts -> dashboard HTML.

    python run_pipeline.py            # full run, writes dashboard/index.html
    python run_pipeline.py --offline  # skip fetching, use committed raw data
"""

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from dashboard.charts import bar_chart, line_chart
from dashboard.fetch import fetch_all
from dashboard.indicators import ECONOMIES, INDICATORS, YEAR_START
from dashboard.metrics import abs_change, cagr, latest, ranking
from dashboard.report import build_report
from dashboard.transform import transform_all

ROOT = Path(__file__).resolve().parent


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()

    raw = ROOT / "data" / "raw"
    charts_dir = ROOT / "dashboard"
    charts_dir.mkdir(exist_ok=True)
    if not args.offline:
        fetch_all(raw)

    tidy = transform_all(raw, INDICATORS)
    sections = []
    for ind, title in INDICATORS.items():
        rows = tidy[ind]
        by_eco: dict[str, list[dict]] = {}
        for r in rows:
            by_eco.setdefault(r["country_iso3"], []).append(r)
        unit = title.split("(")[-1].rstrip(")") if "(" in title else ""
        slug = ind.lower().replace(".", "_")
        chart = line_chart(by_eco, title, unit, charts_dir / f"{slug}.png")
        bar = bar_chart(ranking(by_eco), f"{title} - latest year", unit,
                        charts_dir / f"{slug}_bar.png")
        stats = [{
            "economy": ECONOMIES.get(eco, eco),
            "latest": latest(er)["value"],
            "change": abs_change(er, YEAR_START),
            "cagr": cagr(er, YEAR_START),
        } for eco, er in by_eco.items()]
        stats.sort(key=lambda s: -(s["latest"] or 0))
        sections.append({"title": title, "unit": unit, "chart": chart,
                         "bar": bar, "rows": stats})
    out = build_report(sections, date.today().isoformat(),
                       charts_dir / "index.html")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
