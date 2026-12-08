"""Matplotlib charts: one line chart per indicator, one latest-value bar chart."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .indicators import ECONOMIES

STYLE = {"ITA": ("#d62728", 2.6), "EUU": ("#7f7f7f", 2.2)}


def line_chart(series_by_economy: dict[str, list[dict]], title: str,
               ylabel: str, out: Path) -> Path:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for eco, rows in series_by_economy.items():
        rows = sorted(rows, key=lambda r: r["year"])
        color, lw = STYLE.get(eco, (None, 1.4))
        ax.plot([r["year"] for r in rows], [r["value"] for r in rows],
                label=ECONOMIES.get(eco, eco), color=color, linewidth=lw)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out, dpi=110)
    plt.close(fig)
    return out


def bar_chart(pairs: list[tuple[str, float]], title: str, xlabel: str,
              out: Path) -> Path:
    fig, ax = plt.subplots(figsize=(8, 3.8))
    names = [ECONOMIES.get(e, e) for e, _ in pairs]
    vals = [v for _, v in pairs]
    colors = ["#d62728" if e == "ITA" else "#1f77b4" if e != "EUU" else "#7f7f7f"
              for e, _ in pairs]
    ax.bar(names, vals, color=colors)
    ax.set_title(title)
    ax.set_ylabel(xlabel)
    ax.grid(alpha=0.3, axis="y")
    fig.tight_layout()
    fig.savefig(out, dpi=110)
    plt.close(fig)
    return out
