"""Derived metrics: latest value, change vs 2000, CAGR, latest-year ranking."""


def latest(rows: list[dict]) -> dict:
    return max(rows, key=lambda r: r["year"])


def first_from(rows: list[dict], year: int) -> dict | None:
    """The row at `year`, else the earliest row after it."""
    after = [r for r in rows if r["year"] >= year]
    return min(after, key=lambda r: r["year"]) if after else None


def cagr(rows: list[dict], year_from: int) -> float | None:
    """Compound annual growth rate from the first available year >= year_from."""
    a = first_from(rows, year_from)
    b = latest(rows)
    if not a or b["year"] <= a["year"] or a["value"] <= 0:
        return None
    n = b["year"] - a["year"]
    return (b["value"] / a["value"]) ** (1 / n) - 1


def abs_change(rows: list[dict], year_from: int) -> float | None:
    a = first_from(rows, year_from)
    b = latest(rows)
    if not a or b["year"] <= a["year"]:
        return None
    return b["value"] - a["value"]


def ranking(series_by_economy: dict[str, list[dict]]) -> list[tuple[str, float]]:
    """Latest value per economy, best-first by highest value (caller decides
    whether high is good)."""
    return sorted(
        ((eco, latest(rows)["value"]) for eco, rows in series_by_economy.items() if rows),
        key=lambda t: -t[1],
    )
