"""Draw the two standard California Counts charts for a department.

Usage: python scripts/open_fiscal/charts.py SLUG "Department Name" [SLUG "Name" ...]
       (write SLUG@2020 to start the charts at fiscal_year_begin 2020, for a
       department whose first years in the data are only partly recorded)

Reads data/open-fiscal/departments/<slug>/by_fy.csv and
by_fy_account_category_1.csv and writes, to content/california-counts/images/:

  <slug_underscored>_total_spending.png   bars, one per fiscal year
  <slug_underscored>_category_mix.png     stacked shares, top five categories

Fiscal years are labeled FY + the last two digits of fiscal_year_begin, the
same convention as the earlier posts. Bars are in $ billion when the largest
year reaches $1 billion and in $ million otherwise. Needs pandas, matplotlib.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

DATA = Path("data/open-fiscal/departments")
OUT = Path("content/california-counts/images")
BLUE = "#257de0"
MIX = ["#257de0", "#f47230", "#00b894", "#f2a900", "#6a4ce2"]
OTHER = "#9c9c9c"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 12})


def fy(y):
    return f"FY{int(y) % 100:02d}"


def frame(title):
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
    fig.suptitle(title, x=0.08, ha="left", fontsize=13)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#7f7f7f")
    ax.tick_params(colors="#555555", length=0)
    ax.yaxis.grid(True, color="#dbdbdb", linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def total(slug, name, start=None):
    t = pd.read_csv(DATA / slug / "by_fy.csv").sort_values("fiscal_year_begin")
    if start:
        t = t[t.fiscal_year_begin >= start]
    years = [fy(y) for y in t.fiscal_year_begin]
    big = t["sum"].max() >= 1e9
    vals = t["sum"] / (1e9 if big else 1e6)
    fig, ax = frame(f"{name} Total Spending, {years[0]}-{years[-1]}")
    bars = ax.bar(years, vals, width=0.62, color=BLUE)
    for b, v in zip(bars, vals):
        ax.annotate(f"-${-v:,.1f}" if v < 0 else f"${v:,.1f}", (b.get_x() + b.get_width() / 2, max(v, 0)), xytext=(0, 3),
                    textcoords="offset points", ha="center", va="bottom", fontsize=10)
    ax.set_ylabel("$ billion" if big else "$ million", color="#555555")
    if vals.min() < 0:
        ax.axhline(0, color="#7f7f7f", linewidth=0.8)
    fig.tight_layout()
    fig.savefig(OUT / f"{slug.replace('-', '_')}_total_spending.png")
    plt.close(fig)


def mix(slug, name, start=None):
    c = pd.read_csv(DATA / slug / "by_fy_account_category_1.csv")
    if start:
        c = c[c.fiscal_year_begin >= start]
    c["account_category_1"] = c["account_category_1"].fillna("(blank)").replace("", "(blank)")
    wide = c.pivot_table(index="fiscal_year_begin", columns="account_category_1", values="sum",
                         aggfunc="sum").fillna(0).sort_index()
    wide = wide.clip(lower=0)  # shares of positive spending; negative entries are noted in the post
    top = wide.sum().sort_values(ascending=False).index[:5].tolist()
    shares = wide.div(wide.sum(axis=1), axis=0) * 100
    years = [fy(y) for y in shares.index]
    fig, ax = frame(f"{name} Spending by Category, {years[0]}-{years[-1]}")
    fig.set_size_inches(8, 4.2)
    bottom = pd.Series(0.0, index=shares.index)
    for col, color in zip(top, MIX):
        ax.bar(years, shares[col], bottom=bottom, width=0.62, color=color, label=col,
               edgecolor="white", linewidth=0.8)
        bottom += shares[col]
    rest = shares.drop(columns=top).sum(axis=1)
    if rest.max() > 0.05:
        ax.bar(years, rest, bottom=bottom, width=0.62, color=OTHER, label="All other",
               edgecolor="white", linewidth=0.8)
    ax.set_ylim(0, 100)
    ax.set_ylabel("share of spending, %", color="#555555")
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT / f"{slug.replace('-', '_')}_category_mix.png")
    plt.close(fig)


if __name__ == "__main__":
    args = sys.argv[1:]
    for slug, name in zip(args[::2], args[1::2]):
        slug, _, start = slug.partition("@")
        total(slug, name, int(start) if start else None)
        mix(slug, name, int(start) if start else None)
        print("charts:", slug)
