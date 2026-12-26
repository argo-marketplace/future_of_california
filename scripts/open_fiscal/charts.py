"""Draw the California Counts chart images from the saved Open FI$Cal totals.

Usage: python scripts/open_fiscal/charts.py              (every department)
       python scripts/open_fiscal/charts.py chp calhr    (only these slugs)
       python scripts/open_fiscal/charts.py --out /tmp/x (write somewhere else)
       python scripts/open_fiscal/charts.py --check      (print the figures
                                                          behind each chart)
       python scripts/open_fiscal/charts.py --series     (only the series
                                                          overview charts)
       python scripts/open_fiscal/charts.py --csu        (only the CSU
                                                          campuses charts)

Reads only data/open-fiscal/departments/<slug>/by_fy*.csv (written by pull.py)
and writes PNGs to content/california-counts/images/, so every chart in a post
can be redrawn from figures in the repo.

Every department with data gets two charts, from FY19 or its first year in the
data (CHART_START below sets a different first year for some departments):

  <prefix>_total_spending.png  net spending per fiscal year
  <prefix>_category_mix.png    share of net spending by account category: the
                               five largest categories over the charted years,
                               plus everything else as "All other". Offsets such
                               as internal cost recovery are negative and are
                               drawn below zero; a year whose net
                               total is zero or negative has no shares and is
                               left blank with a note.

Chart titles use the department names in data/open-fiscal/request.csv. The
Governor's Office (chart1 to chart4) and GovOps (govops_*) posts have their
own charts, drawn by governors_office() and govops() below.

Fiscal years are labeled by the year they begin, as the posts do: FY19 is
fiscal_year_begin 2019, that is July 2019 to June 2020. Needs pandas and
matplotlib.
"""
import argparse
import csv
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

DATA = Path("data/open-fiscal/departments")
OUT = Path("content/california-counts/images")

REQUEST = Path("data/open-fiscal/request.csv")
FIRST_YEAR = 2019  # department series start at FY19, or later if the data does
# Departments whose posts chart a different span. An earlier year where the post
# reads the ledger back that far; a later one where the first years in the data
# are only partly recorded or carry large opening reversals (each post says so).
CHART_START = {
    "inspector-general": 2016, "victim-compensation-board": 2016, "aging": 2016,
    "pesticide-regulation": 2016, "toxic-substances-control": 2016,
    "alcoholic-beverage-control": 2016,
    "post": 2017, "hcai": 2018, "managed-health-care": 2017, "child-support-services": 2017,
    "civil-rights": 2018, "judicial-branch": 2018, "student-aid-commission": 2018,
    "military-department": 2018, "energy-commission": 2018, "conservation": 2018,
    "conservation-corps": 2018, "food-and-agriculture": 2018,
    "rehabilitation": 2020, "privacy-protection": 2022,
    "api-affairs": 2021, "hsr-inspector-general": 2024,
}
SPECIAL = {"governors-office", "govops"}

# House style, taken from the December 2026 department charts.
BLUE, ORANGE, GREEN, GOLD, PURPLE, GRAY = (
    "#257DE0", "#F47230", "#00B894", "#F2A600", "#6A4CE2", "#A0A0A0")
PALETTE = [BLUE, ORANGE, GREEN, GOLD, PURPLE]
INK, MUTED, GRID = "#1A1A1A", "#7F7F7F", "#E6E6E6"
SIZE, DPI = (8, 4.2), 150


def style():
    names = {f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams.update({
        "font.family": "Inter" if "Inter" in names else "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": MUTED,
        "axes.labelcolor": MUTED,
        "axes.titlesize": 13,
        "axes.titlelocation": "left",
        "axes.titlecolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.frameon": False,
        "savefig.facecolor": "white",
        "text.parse_math": False,  # titles and labels use $ for dollars
    })


def fy(year):
    return f"FY{year % 100:02d}"


def span(years):
    return f"{fy(years[0])}-{fy(years[-1])}"


def axes(title):
    fig, ax = plt.subplots(figsize=SIZE)
    ax.set_title(textwrap.fill(title, 62), pad=12)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", length=0, pad=6)
    return fig, ax


def save(fig, path, note=None):
    if note:
        fig.text(0.01, 0.01, note, fontsize=8, color=MUTED, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.03 if note else 0, 1, 1))
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print(f"wrote {path}")


def load(slug, name="by_fy"):
    return pd.read_csv(DATA / slug / f"{name}.csv")


def totals(slug, start=None, end=None):
    t = load(slug).set_index("fiscal_year_begin")["sum"].sort_index()
    return t.loc[start:end]


def pivot(slug, column, start=None, end=None):
    d = load(slug, f"by_fy_{column}")
    p = d.pivot_table(index="fiscal_year_begin", columns=column, values="sum",
                      aggfunc="sum", fill_value=0.0).sort_index()
    return p.loc[start:end]


def unit_for(values):
    """Billions when the largest year is a billion or more, else millions."""
    return (1e9, "billion") if max(abs(v) for v in values) >= 1e9 else (1e6, "million")


def money(v, scale, suffix=""):
    return f"-${abs(v) / scale:,.1f}{suffix}" if v < 0 else f"${v / scale:,.1f}{suffix}"


def bar_labels(ax, xs, values, scale, suffix=""):
    """Label each bar with its dollar value; values are in dollars, bars in units of scale."""
    pad = 0.012 * (ax.get_ylim()[1] - ax.get_ylim()[0])
    for x, v in zip(xs, values):
        y = v / scale
        ax.text(x, y + (pad if v >= 0 else -pad), money(v, scale, suffix), ha="center",
                va="bottom" if v >= 0 else "top", fontsize=9, color=INK)


# ---------------------------------------------------------------- departments

def total_chart(slug, name, prefix, start, out):
    t = totals(slug, start)
    scale, unit = unit_for(t.values)
    fig, ax = axes(f"{name} Total Spending, {span(list(t.index))}")
    xs = range(len(t))
    ax.bar(xs, t.values / scale, width=0.6, color=BLUE)
    ax.set_xticks(list(xs), [fy(y) for y in t.index])
    ax.set_ylabel(f"$ {unit}")
    ax.axhline(0, color=MUTED, linewidth=0.8)
    lo, hi = ax.get_ylim()
    ax.set_ylim(lo, hi * 1.05)
    bar_labels(ax, xs, t.values, scale)
    save(fig, out / f"{prefix}_total_spending.png")
    return t


def category_shares(slug, start):
    p = pivot(slug, "account_category_1", start)
    t = totals(slug, start)
    top = p.sum().sort_values(ascending=False).index[:5].tolist()
    parts = p[top].copy()
    parts["All other"] = t - parts.sum(axis=1)
    ok = t > 0
    shares = parts.div(t.where(ok), axis=0) * 100
    return shares, ok, t


def mix_chart(slug, name, prefix, start, out):
    shares, ok, t = category_shares(slug, start)
    years = list(shares.index)
    fig, ax = axes(f"{name} Spending by Category, {span(years)}")
    xs = list(range(len(years)))
    up = [0.0] * len(xs)
    down = [0.0] * len(xs)
    colors = PALETTE + [GRAY]
    for col, color in zip(shares.columns, colors):
        vals = shares[col].fillna(0).tolist()
        bottoms = [up[i] if v >= 0 else down[i] for i, v in enumerate(vals)]
        ax.bar(xs, vals, bottom=bottoms, width=0.6, color=color, label=col,
               edgecolor="white", linewidth=0.6)
        for i, v in enumerate(vals):
            if v >= 0:
                up[i] += v
            else:
                down[i] += v
    for i, good in enumerate(ok.tolist()):
        if not good:
            ax.text(xs[i], 50, "net total\nbelow zero", ha="center", va="center",
                    fontsize=8, color=MUTED)
    ax.set_xticks(xs, [fy(y) for y in years])
    ax.set_ylabel("share of net spending, %")
    if min(down) < 0:
        ax.axhline(0, color=MUTED, linewidth=0.8)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9,
              handlelength=1.6, borderaxespad=0)
    note = None
    if min(down) < -0.5 or not ok.all():
        note = ("Shares are of net spending. Negative entries, such as internal cost "
                "recovery and reversals, are drawn below zero.")
    save(fig, out / f"{prefix}_category_mix.png", note)
    return shares


def names():
    """Department names for chart titles, as request.csv gives them."""
    return {r["slug"]: r["name"] for r in csv.DictReader(open(REQUEST))}


def department(slug, out):
    name = names()[slug]
    have = totals(slug)
    start = CHART_START.get(slug, max(FIRST_YEAR, int(have.index.min())))
    prefix = slug.replace("-", "_")
    return total_chart(slug, name, prefix, start, out), mix_chart(slug, name, prefix, start, out)


# ----------------------------------------------------------- Governor's Office

def governors_office(out):
    """Charts for 'What the Governor's Checkbook Tells Us' (Dept 0500).

    The post covers FY19-FY24 and sets FY25 aside, so these charts do too.
    """
    slug, start, end = "governors-office", 2019, 2024
    t = totals(slug, start, end)
    years = list(t.index)
    xs = list(range(len(years)))
    labels = [fy(y) for y in years]
    found = {"total": t}

    fig, ax = axes(f"Governor's Office Total Spending, {span(years)}")
    ax.bar(xs, t.values / 1e6, width=0.6, color=BLUE)
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million")
    ax.set_ylim(0, t.max() / 1e6 * 1.12)
    bar_labels(ax, xs, t.values, 1e6, "M")
    save(fig, out / "chart1_total.png", "Source: Open FI$Cal, Dept. 0500. FY25 not shown.")

    kind = pivot(slug, "account_type_1", start, end)
    personnel = kind["Personal services"]
    operating = kind["Operating Expense & Equipment"]
    found["personnel"], found["operating"] = personnel, operating
    fig, ax = axes("Personnel vs. Operating Spending")
    ax.bar(xs, personnel / 1e6, width=0.6, color=BLUE, label="Personnel")
    ax.bar(xs, operating / 1e6, width=0.6, bottom=personnel / 1e6, color=ORANGE,
           label="Operating")
    for x, p, tot in zip(xs, personnel, t):
        ax.text(x, p / 2e6, f"${p / 1e6:.1f}M\n({p / tot:.0%})", ha="center",
                va="center", fontsize=8.5, color="white")
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million")
    ax.set_ylim(0, t.max() / 1e6 * 1.12)
    ax.legend(loc="upper left", fontsize=9)
    save(fig, out / "chart2_personnel_ops.png",
         "Personnel = personal services; operating = operating expense and equipment.")

    sub = pivot(slug, "account_sub_category", start, end)
    exempt, civil = sub["Exempt & Statutory Employees"], sub["Civil Service Employees"]
    found["exempt"], found["civil"] = exempt, civil
    fig, ax = axes("Exempt/Statutory Employee Earnings")
    ax.bar(xs, exempt / 1e6, width=0.6, color=BLUE)
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million")
    ax.set_ylim(0, exempt.max() / 1e6 * 1.18)
    for x, e, c in zip(xs, exempt, civil):
        ax.text(x, e / 1e6 + 0.3, f"${e / 1e6:.1f}M", ha="center", va="bottom",
                fontsize=9, color=INK)
        ax.text(x, e / 2e6, f"{e / c:.0f}:1", ha="center", va="center",
                fontsize=9, color="white", fontweight="bold")
    save(fig, out / "chart3_exempt_civil.png",
         "Ratio = exempt earnings per dollar of civil service earnings "
         f"(civil service ${civil.min() / 1e3:.0f}K to ${civil.max() / 1e3:.0f}K a year).")

    cat = pivot(slug, "account_category_1", start, end)
    picks = [("Information Technology", "IT", BLUE), ("Travel", "Travel", ORANGE),
             ("Communications", "Communications", GOLD)]
    found["operating_categories"] = cat[[c for c, _, _ in picks]]
    fig, ax = axes("Selected Operating Categories")
    w = 0.26
    for k, (col, label, color) in enumerate(picks):
        ax.bar([x + (k - 1) * w for x in xs], cat[col] / 1e6, width=w, color=color,
               label=label)
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million")
    ax.set_ylim(0, found["operating_categories"].max().max() / 1e6 * 1.12)
    ax.legend(loc="upper right", fontsize=9)
    save(fig, out / "chart4_operating.png")
    return found


# ---------------------------------------------------------------------- GovOps

def govops(out):
    """Charts for 'Inside the Back Office' (Dept 0511, GovOps Secretary)."""
    slug = "govops"
    t = totals(slug)
    years = list(t.index)
    xs = list(range(len(years)))
    labels = [fy(y) for y in years]
    cat = pivot(slug, "account_category_1").reindex(years, fill_value=0.0)
    col = lambda name: cat[name] if name in cat else pd.Series(0.0, index=years)
    consulting = col("Consulting & Professional Svcs")
    salaries, benefits = col("Salaries & Wages"), col("Staff Benefits")
    personnel = salaries + benefits
    other = t - consulting - personnel
    found = {"total": t, "consulting": consulting, "salaries": salaries,
             "benefits": benefits, "other": other}

    fig, ax = axes("GovOps Secretary Office: Total Spending by Category")
    up = [0.0] * len(xs)
    for series, color, label in [(consulting, ORANGE, "Consulting & professional svcs"),
                                 (personnel, BLUE, "Personnel (salaries + benefits)"),
                                 (other, GRAY, "Other (net)")]:
        vals = (series / 1e6).tolist()
        ax.bar(xs, vals, bottom=up, width=0.6, color=color, label=label,
               edgecolor="white", linewidth=0.6)
        up = [u + v for u, v in zip(up, vals)]
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million")
    ax.set_ylim(min(0, min(other) / 1e6), t.max() / 1e6 * 1.12)
    bar_labels(ax, xs, t.values, 1e6, "M")
    ax.legend(loc="upper right", fontsize=9)
    save(fig, out / "govops_total_spending.png")

    fig, ax = axes("GovOps Secretary Office: Personnel Spending")
    ax.bar(xs, salaries / 1e6, width=0.6, color=BLUE, label="Salaries & wages")
    ax.bar(xs, benefits / 1e6, width=0.6, bottom=salaries / 1e6, color=GREEN,
           label="Staff benefits")
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million")
    ax.set_ylim(0, personnel.max() / 1e6 * 1.12)
    bar_labels(ax, xs, personnel.values, 1e6, "M")
    ax.legend(loc="upper left", fontsize=9)
    save(fig, out / "govops_personnel.png")

    fig, ax = axes("Consulting vs. Personnel: Where the Money Goes")
    ax.plot(xs, consulting.clip(lower=1e4) / 1e6, color=ORANGE, marker="o",
            linewidth=2, label="Consulting & professional svcs")
    ax.plot(xs, personnel / 1e6, color=BLUE, marker="s", linewidth=2,
            label="Personnel (salaries + benefits)")
    ax.set_yscale("log")
    ax.set_ylim(0.1, max(consulting.max(), personnel.max()) / 1e6 * 2)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
        lambda v, _: f"${v:g}M"))
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ million, log scale")
    ax.legend(loc="upper right", fontsize=9)
    save(fig, out / "govops_consulting_vs_personnel.png")
    return found


# ---------------------------------------------------------------- the series

def series(out):
    """Charts for the series overview post: every department with FY19-FY25 data."""
    have = [p.name for p in sorted(DATA.iterdir()) if (p / "by_fy.csv").exists()]
    full = [s for s in have if totals(s).index.min() <= 2019 and totals(s).index.max() >= 2025]
    years = list(range(2019, 2026))
    xs = list(range(len(years)))
    labels = [fy(y) for y in years]
    funds = pd.concat([pivot(s, "fund_group_1", 2019, 2025).reindex(years, fill_value=0.0)
                       for s in full], axis=1).T.groupby(level=0).sum().T
    total = sum(totals(s, 2019, 2025).reindex(years, fill_value=0.0) for s in full)
    groups = [("Federal Funds", "Federal", BLUE), ("General Fund", "General Fund", ORANGE),
              ("Special Funds", "Special funds", GREEN),
              ("Other NonGovt Cost Funds", "Other non-governmental", GOLD)]
    named = [g for g, _, _ in groups]
    rest = total - funds[named].sum(axis=1)  # bond funds and lines with no fund group
    found = {"departments": pd.Series(full), "total": total, "funds": funds}
    fig, ax = axes(f"Combined Spending of {len(full)} Departments by Fund, {span(years)}")
    up = [0.0] * len(xs)
    for col, label, color in groups + [(None, "Bond and unlabeled", GRAY)]:
        vals = ((funds[col] if col else rest) / 1e9).tolist()
        ax.bar(xs, vals, bottom=up, width=0.6, color=color, label=label,
               edgecolor="white", linewidth=0.6)
        up = [u + v for u, v in zip(up, vals)]
    ax.set_xticks(xs, labels)
    ax.set_ylabel("$ billion")
    ax.set_ylim(0, max(up) * 1.12)
    bar_labels(ax, xs, [u * 1e9 for u in up], 1e9)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9, borderaxespad=0)
    save(fig, out / "series_combined_by_fund.png",
         "Departments with files for every year FY19-FY25. Transfers between departments may be counted twice.")

    frames = [pivot(s, "account_category_1", 2019, 2025).reindex(years, fill_value=0.0) for s in full]
    cats = pd.concat(frames, axis=1).T.groupby(level=0).sum().T
    picks = [("Grants and Subventions", "Grants", BLUE),
             ("Consulting & Professional Svcs", "Consulting", ORANGE),
             ("Salaries & Wages", "Salaries", GREEN),
             ("Staff Benefits", "Benefits", PURPLE)]
    found["categories"] = cats[[c for c, _, _ in picks]]
    base = found["categories"].loc[2019]
    fig, ax = axes("Growth Since FY19 in Four Kinds of Spending, All Departments")
    for col, label, color in picks:
        ax.plot(xs, (cats[col] / base[col]).tolist(), color=color, marker="o", linewidth=2,
                label=f"{label} (${base[col] / 1e9:,.1f}B in FY19)")
    ax.axhline(1, color=MUTED, linewidth=0.8)
    ax.set_xticks(xs, labels)
    ax.set_ylabel("times FY19 level")
    ax.legend(loc="upper left", fontsize=9)
    save(fig, out / "series_growth_by_kind.png",
         "Same departments as the fund chart. Account categories as Open FI$Cal labels them.")
    return found


# ------------------------------------------------------------- CSU campuses

def csu(out):
    """Charts for the CSU campuses post: the 23 campus business units and the
    trustees' fiscal management unit (6620), each a folder under DATA."""
    slugs = [r["slug"] for r in csv.DictReader(open(REQUEST))
             if 6620 <= int(r["bu"]) <= 6850 and r["bu"] != "6645"]
    slugs = [s for s in slugs if (DATA / s / "by_fy.csv").exists()]
    campuses = [s for s in slugs if s != "csu-trustees"]
    years = list(range(2020, 2026))
    xs = list(range(len(years)))
    t = {s: totals(s, 2020, 2025).reindex(years, fill_value=0.0) for s in slugs}
    camp = sum(t[s] for s in campuses)
    found = {"campuses": camp, "trustees": t["csu-trustees"]}
    fig, ax = axes(f"CSU Spending in Open FI$Cal: {len(campuses)} Campuses and the Trustees, {span(years)}")
    ax.bar(xs, camp / 1e9, width=0.6, color=BLUE, label=f"{len(campuses)} campuses")
    ax.bar(xs, t["csu-trustees"] / 1e9, bottom=camp / 1e9, width=0.6, color=ORANGE,
           label="Trustees' fiscal management unit")
    both = camp + t["csu-trustees"]
    ax.set_xticks(xs, [fy(y) for y in years])
    ax.set_ylabel("$ billion")
    ax.set_ylim(0, both.max() / 1e9 * 1.15)
    bar_labels(ax, xs, both.values, 1e9)
    ax.legend(loc="upper left", fontsize=9)
    save(fig, out / "csu_combined_spending.png")

    names_ = names()
    change = pd.Series({names_[s]: t[s][2025] / t[s][2020] - 1 for s in campuses}).sort_values()
    found["change"] = change
    fig, ax = plt.subplots(figsize=(8, 6.4))
    ax.set_title(textwrap.fill(f"Change in Campus Spending, {span([2020, 2025])}", 62), pad=12)
    ax.barh(range(len(change)), change.values * 100,
            color=[BLUE if v >= 0 else ORANGE for v in change.values], height=0.7)
    ax.set_yticks(range(len(change)), change.index, fontsize=8.5)
    ax.axvline(0, color=MUTED, linewidth=0.8)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    ax.set_xlabel("percent change, FY20 to FY25")
    for i, v in enumerate(change.values):
        ax.text(v * 100 + (1 if v >= 0 else -1), i, f"{v * 100:+.0f}%", va="center",
                ha="left" if v >= 0 else "right", fontsize=8, color=INK)
    lo, hi = ax.get_xlim()
    ax.set_xlim(lo - 8, hi + 8)
    save(fig, out / "csu_campus_change.png")
    return found


# ------------------------------------------------------------------------ main

def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("slugs", nargs="*", help="department folders to draw (default: all)")
    ap.add_argument("--out", type=Path, default=OUT, help="where to write the PNGs")
    ap.add_argument("--check", action="store_true", help="print the figures behind each chart")
    ap.add_argument("--series", action="store_true",
                    help="draw only the series overview charts (series_*.png)")
    ap.add_argument("--csu", action="store_true",
                    help="draw only the CSU campuses charts (csu_*.png)")
    args = ap.parse_args(argv)
    style()
    if args.series or args.csu:
        found = series(args.out) if args.series else csu(args.out)
        if args.check:
            for key, frame in found.items():
                print(f"-- {key}")
                print(frame.to_string() if key == "departments"
                      else (frame * 100).round(1).to_string() if key == "change"
                      else (frame / 1e9).round(2).to_string())
        return
    have = sorted(p.name for p in DATA.iterdir() if (p / "by_fy.csv").exists())
    slugs = args.slugs or have
    unknown = [s for s in slugs if s not in names()]
    if unknown:
        sys.exit(f"not in {REQUEST}: {', '.join(unknown)}")
    missing = [s for s in slugs if s not in have]
    for s in missing:
        print(f"skipped {s}: no saved data in {DATA / s}", file=sys.stderr)
    for slug in [s for s in slugs if s in have]:
        if slug == "governors-office":
            found = governors_office(args.out)
        elif slug == "govops":
            found = govops(args.out)
        else:
            total, shares = department(slug, args.out)
            found = {"total": total, "shares": shares}
        if args.check:
            print(f"\n== {slug}")
            for key, frame in found.items():
                print(f"-- {key}")
                print(frame.round(1).to_string() if key == "shares"
                      else (frame / 1e6).round(1).to_string())


if __name__ == "__main__":
    main(sys.argv[1:])
