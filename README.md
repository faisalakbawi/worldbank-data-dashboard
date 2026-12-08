# worldbank-data-dashboard

A small, reproducible data pipeline: pull World Bank indicators for Italy and
its EU peers from the free, keyless World Bank API, compute trends, and render
a self-contained HTML dashboard with matplotlib charts. Raw API responses are
committed, so the whole dashboard rebuilds offline and CI can regenerate it
byte for byte from the same inputs.

**View the dashboard:** open
[`dashboard/index.html`](dashboard/index.html) after cloning (self-contained,
charts embedded as base64). The same charts are committed as PNGs in
[`dashboard/`](dashboard).

## Indicators

| Indicator | Code |
|---|---|
| GDP per capita (current US$) | NY.GDP.PCAP.CD |
| Unemployment, total (% of labor force) | SL.UEM.TOTL.ZS |
| CO2 emissions per capita (t, AR5) | EN.GHG.CO2.PC.CE.AR5 |
| Individuals using the Internet (% of population) | IT.NET.USER.ZS |

Economies: Italy, Germany, France, Spain, and the EU aggregate. 2000-latest.

### GDP per capita
![GDP per capita](dashboard/ny_gdp_pcap_cd.png)

### Unemployment
![Unemployment](dashboard/sl_uem_totl_zs.png)

## What the data shows (as of the Dec 8, 2026 fetch)

- Italy's unemployment fell from a 2014 peak (~12.7%) to 6.5% in 2024,
  near its series low (6.1% in 2007) and close to the EU aggregate (5.9%),
  while Spain remains the outlier at 11.4% despite a long decline from its
  2013 peak (~26%).
- GDP per capita: Italy's 2024 value ($40.4k) is still below its 2008 peak
  ($40.8k) in current US dollars, while Germany went from $23.9k to $56.1k
  over 2000-2024 - the chart makes the lost decade obvious in a way a number
  table does not.
- CO2 per capita: all four countries decline over the period; Italy ends
  (5.1t) below Germany (6.9t), above France (4.0t).
- Internet use: the 2000 gap (Italy 23%, Germany 30%) has closed; in 2024
  Italy (89%) sits a few points below Germany (93%). The World Bank publishes
  no EU aggregate for this indicator, so the dashboard shows the four
  countries only.

Numbers shift slightly as the World Bank revises; the pipeline re-fetches on
demand and the committed raw JSON is the snapshot these statements came from.

## How it works

```
run_pipeline.py
  fetch.py     World Bank API -> data/raw/*.json (cached, committed)
  transform.py raw JSON -> tidy rows (economy, year, value)
  metrics.py   latest / change since 2000 / CAGR / ranking
  charts.py    line + bar PNGs (matplotlib, Agg backend)
  report.py    self-contained index.html (base64-embedded charts)
```

`python run_pipeline.py --offline` skips the network entirely and rebuilds
from committed data - this is what CI runs.

## Run it

```
pip install -r requirements.txt
python -m pytest            # 10 tests
python run_pipeline.py      # live fetch, or --offline for committed data
```

## Honest limits

- Four indicators and five economies, chosen for a readable dashboard, not
  for statistical depth. The World Bank API has hundreds of indicators; the
  fetch/transform code takes any of them, but claims here cover only these.
- GDP per capita in current US$ mixes real growth, inflation and FX moves;
  the stagnation statement is about that series as published, not PPP-adjusted
  income.
- World Bank revises history, so a fresh fetch can slightly change old years;
  tests pin the committed snapshot instead of live values.
- CO2 uses the AR5 indicator, whose coverage and methodology differ from the
  discontinued EN.ATM.CO2E.PC series.

## Data and licensing

World Development Indicators, World Bank (CC BY-4.0), via
<https://api.worldbank.org>. Code is MIT.

Built with AI assistance.
