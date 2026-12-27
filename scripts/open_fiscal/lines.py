"""Figures and charts for the California Counts "line item" posts (303 to 317).

Usage: python scripts/open_fiscal/lines.py              (draw every chart)
       python scripts/open_fiscal/lines.py --check      (also print the figures)
       python scripts/open_fiscal/lines.py --out /tmp/x (write somewhere else)

Each of these posts follows one kind of spending across every department, where
the department posts read one ledger at a time. Reads only the saved totals in
data/open-fiscal/departments/ and uses the house style in charts.py.

PANEL is every department with a file for each year FY19 to FY25, except the
Department of Rehabilitation, whose FY19 is only partly recorded.

Account categories, sub-categories and fund groups are saved in full. The more
detailed account descriptions are not: pull.py keeps the 60 largest per
department and year and sums the rest as "(other)". account() therefore also
returns a ceiling on what could be hidden: for each department and year where
the account is missing and an "(other)" row exists, the 60th-largest kept value
(when positive) is the most the missing account could have been.
"""
import argparse
from pathlib import Path

import pandas as pd

import charts as c
from charts import BLUE, GOLD, GRAY, GREEN, MUTED, ORANGE, PURPLE, plt

YEARS = list(range(2019, 2026))
XS = list(range(len(YEARS)))
LABELS = [c.fy(y) for y in YEARS]
NOTE = "132 departments with files for every year FY19-FY25. Unaudited Open FI$Cal data."
KEPT = "Accounts outside a department's 60 largest are not included. "
# Accounts that first appear after FY19 and carry no category (see blank()).
NEW = ["Grnt&Subven-Other Msc Pmts&Svc", "Loan Principal Disbursements",
       "Info Tech Service-Subscription", "Right-to-use SBITA-Amortizable"]
_cache = {}


def panel():
    out = []
    for p in sorted(c.DATA.iterdir()):
        if not (p / "by_fy.csv").exists() or p.name == "rehabilitation":
            continue
        have = set(pd.read_csv(p / "by_fy.csv").fiscal_year_begin.astype(int))
        if have >= set(YEARS):
            out.append(p.name)
    return out


def rows(column):
    """All departments' rows for one by_fy_<column> file, panel and years only."""
    if column not in _cache:
        parts = []
        for s in panel():
            f = c.DATA / s / f"by_fy_{column}.csv"
            if f.exists():
                parts.append(pd.read_csv(f, keep_default_na=False).assign(slug=s))
        d = pd.concat(parts)
        d["fy"] = d.fiscal_year_begin.astype(int)
        _cache[column] = d[d.fy.isin(YEARS)]
    return _cache[column]


def by_dept(column, values):
    """Dollars per department (rows) and year (columns) for one or more values."""
    d = rows(column)
    values = [values] if isinstance(values, str) else values
    t = d[d[column].isin(values)].pivot_table(index="slug", columns="fy", values="sum", aggfunc="sum")
    t = t.reindex(columns=YEARS).fillna(0.0)
    return t.loc[t.abs().sum(axis=1).sort_values(ascending=False).index]


def account(name):
    """by_dept() for one account description, and the yearly ceiling on hidden amounts."""
    d = rows("account_description_1")
    hidden = dict.fromkeys(YEARS, 0.0)
    for (_, fy), g in d.groupby(["slug", "fy"]):
        names = set(g.account_description_1)
        if "(other)" in names and name not in names:
            hidden[fy] += max(g[g.account_description_1 != "(other)"]["sum"].min(), 0.0)
    return by_dept("account_description_1", name), pd.Series(hidden)


def totals():
    d = pd.concat([pd.read_csv(c.DATA / s / "by_fy.csv").assign(slug=s) for s in panel()])
    d["fy"] = d.fiscal_year_begin.astype(int)
    d = d[d.fy.isin(YEARS)]
    return (d.pivot_table(index="slug", columns="fy", values="sum", aggfunc="sum"),
            d.pivot_table(index="slug", columns="fy", values="count", aggfunc="sum"))


# ------------------------------------------------------------------- drawing

def stack(out, name, title, parts, unit="million", note=NOTE):
    """Stacked bars with the yearly total on top. parts: [(label, series, color)]."""
    scale = 1e9 if unit == "billion" else 1e6
    fig, ax = c.axes(title)
    up, down = [0.0] * 7, [0.0] * 7
    for label, s, color in parts:
        vals = (s.reindex(YEARS) / scale).tolist()
        base = [up[i] if v >= 0 else down[i] for i, v in enumerate(vals)]
        ax.bar(XS, vals, bottom=base, width=0.6, color=color, label=label,
               edgecolor="white", linewidth=0.6)
        for i, v in enumerate(vals):
            if v >= 0:
                up[i] += v
            else:
                down[i] += v
    net = sum(s.reindex(YEARS) for _, s, _ in parts)
    top = max(up)
    ax.set_ylim(min(down) * 1.1, top * 1.12)
    for x, u, v in zip(XS, up, net):
        ax.text(x, u + top * 0.012, c.money(v, scale), ha="center", va="bottom", fontsize=9, color=c.INK)
    ax.set_xticks(XS, LABELS)
    ax.set_ylabel(f"$ {unit}")
    if min(down) < 0:
        ax.axhline(0, color=MUTED, linewidth=0.8)
    if len(parts) > 1:
        ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9, borderaxespad=0)
    c.save(fig, out / f"{name}.png", note)


def lines(out, name, title, series, ylabel, fmt="{:.1f}", note=NOTE, baseline=None):
    """Line chart with the last point labeled. series: [(label, series, color)]."""
    fig, ax = c.axes(title)
    ends = []
    for label, s, color in series:
        v = s.reindex(YEARS).tolist()
        ax.plot(XS, v, color=color, marker="o", linewidth=2, label=label)
        ends.append((v[-1], color))
    if baseline is not None:
        ax.axhline(baseline, color=MUTED, linewidth=0.8)
    else:
        ax.set_ylim(0, None)
    lo, hi = ax.get_ylim()
    gap, last = (hi - lo) * 0.05, None
    for v, color in sorted(ends, key=lambda e: e[0]):  # push close labels apart
        y = v if last is None else max(v, last + gap)
        ax.text(XS[-1] + 0.15, y, fmt.format(v), va="center", fontsize=9, color=color)
        last = y
    ax.set_xticks(XS, LABELS)
    ax.set_xlim(-0.3, 6.95)
    ax.set_ylabel(ylabel)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=9, borderaxespad=0)
    c.save(fig, out / f"{name}.png", note)


def rest(t, *slugs):
    return t.drop(index=list(slugs)).sum()


# --------------------------------------------------------------------- posts

def overtime(o):
    t, hid = account("OT Earn Oth than to Temp Help")
    base, _ = account("Earnings - Perm Civil Svc Empl")
    big = ["cal-fire", "chp", "state-hospitals"]
    stack(o, "line_overtime_by_department", "Overtime Pay by Department, FY19-FY25",
          [("CAL FIRE", t.loc["cal-fire"], ORANGE), ("Highway Patrol", t.loc["chp"], BLUE),
           ("State Hospitals", t.loc["state-hospitals"], GREEN), ("All other", rest(t, *big), GRAY)],
          note=KEPT + NOTE)
    r = t / base.reindex(t.index) * 100
    others = rest(t, *big) / rest(base, *big) * 100
    lines(o, "line_overtime_per_100_salary", "Overtime per $100 of Permanent Civil Service Pay, FY19-FY25",
          [("CAL FIRE", r.loc["cal-fire"], ORANGE), ("Highway Patrol", r.loc["chp"], BLUE),
           ("State Hospitals", r.loc["state-hospitals"], GREEN), ("All other", others, MUTED)],
          "dollars", "${:.0f}", note=KEPT + NOTE)
    return {"overtime": t, "hidden at most": hid, "permanent pay": base,
            "per $100": pd.concat([r.loc[big], others.to_frame("other").T])}


def travel(o):
    t = by_dept("account_category_1", "Travel")
    oos = by_dept("account_sub_category", "Out-of-State Travel")
    big = ["general-services", "public-health", "cal-fire"]
    stack(o, "line_travel_total", "Travel Spending, FY19-FY25",
          [("General Services", t.loc["general-services"], GOLD), ("Public Health", t.loc["public-health"], GREEN),
           ("CAL FIRE", t.loc["cal-fire"], ORANGE), ("All other", rest(t, *big), BLUE)])
    stack(o, "line_travel_out_of_state", "Out-of-State Travel, FY19-FY25",
          [("Out-of-state", oos.sum(), BLUE)])
    air, hid = account("Travel-In State-Commercial Air")
    return {"travel": t, "out of state": oos, "in-state air": air, "air hidden at most": hid,
            "all other": rest(t, *big).to_frame("other").T}


def facilities(o):
    t = by_dept("account_category_1", "Facilities Operation")
    st, h1 = account("Rent - Bldgs & Grounds (State)")
    pv, h2 = account("Rent -Bldgs&Grounds(Non State)")
    rep, h3 = account("Special Repairs & Defer Mainte")
    big = ["judicial-branch", "general-services", "cal-fire"]
    stack(o, "line_facilities_total", "Facilities Operation, FY19-FY25",
          [("Judicial Branch", t.loc["judicial-branch"], PURPLE), ("General Services", t.loc["general-services"], GOLD),
           ("CAL FIRE", t.loc["cal-fire"], ORANGE), ("All other", rest(t, *big), BLUE)])
    lines(o, "line_facilities_rent", "Building Rent Outside the Courts, FY19-FY25",
          [("State-owned", rest(st, "judicial-branch") / 1e6, BLUE),
           ("Not state-owned", rest(pv, "judicial-branch") / 1e6, ORANGE)],
          "$ million", "${:.0f}M", note=KEPT + NOTE)
    return {"facilities": t, "state rent": st, "private rent": pv, "special repairs": rep,
            "hidden at most": pd.DataFrame({"state": h1, "private": h2, "repairs": h3}).T,
            "rent excl courts": pd.DataFrame({"state": rest(st, "judicial-branch"),
                                              "private": rest(pv, "judicial-branch")}).T}


def utilities(o):
    t = by_dept("account_category_1", "Utilities")
    gas, h1 = account("Natural Gas")
    el, h2 = account("Electricity")
    stack(o, "line_utilities_total", "Utilities Spending, FY19-FY25",
          [("General Services", t.loc["general-services"], GOLD), ("Judicial Branch", t.loc["judicial-branch"], PURPLE),
           ("State Hospitals", t.loc["state-hospitals"], GREEN),
           ("All other", rest(t, "general-services", "judicial-branch", "state-hospitals"), BLUE)])
    lines(o, "line_utilities_gas_electricity", "Natural Gas and Electricity, FY19-FY25",
          [("Natural gas", gas.sum() / 1e6, ORANGE), ("Electricity", el.sum() / 1e6, BLUE)],
          "$ million", "${:.0f}M", note=KEPT + NOTE)
    return {"utilities": t, "gas": gas, "electricity": el, "hidden at most": pd.DataFrame({"gas": h1, "el": h2}).T}


def health(o):
    h, hid = account("Health Insurance")
    s = by_dept("account_category_1", "Salaries & Wages").sum()
    r = by_dept("account_sub_category", "Retirment Benefits").sum()
    b = by_dept("account_category_1", "Staff Benefits").sum()
    stack(o, "line_health_insurance_total", "Health Insurance for State Employees, FY19-FY25",
          [("Health insurance", h.sum(), BLUE)], note=KEPT + NOTE)
    lines(o, "line_health_insurance_growth", "Growth Since FY19: Health Insurance, Salaries and Retirement",
          [("Health insurance", h.sum() / h.sum()[2019], BLUE), ("Salaries and wages", s / s[2019], GREEN),
           ("Retirement benefits", r / r[2019], PURPLE)],
          "times FY19 level", "{:.2f}x", baseline=1, note=KEPT + NOTE)
    return {"health": h, "hidden at most": hid, "salaries": s, "retirement": r, "staff benefits": b}


def opeb(o):
    t, hid = account("OPEB Employer Contribution")
    stack(o, "line_opeb_total", "Employer Contributions to Retiree Health (OPEB), FY19-FY25",
          [("EDD", t.loc["edd"], ORANGE), ("All other", rest(t, "edd"), BLUE)], note=KEPT + NOTE)
    s = by_dept("account_category_1", "Salaries & Wages")
    lines(o, "line_opeb_per_100_salary", "Retiree Health Contributions per $100 of Salaries, FY19-FY25",
          [("EDD", t.loc["edd"] / s.loc["edd"] * 100, ORANGE),
           ("All other", rest(t, "edd") / rest(s, "edd") * 100, BLUE)],
          "dollars", "${:.2f}", note=KEPT + NOTE)
    return {"opeb": t, "hidden at most": hid, "departments above zero": (t > 0).sum(),
            "edd per 100": t.loc["edd"] / s.loc["edd"] * 100, "other per 100": rest(t, "edd") / rest(s, "edd") * 100}


def workers_comp(o):
    t, hid = account("Workers' Compensation")
    s = by_dept("account_category_1", "Salaries & Wages")
    big = ["chp", "cal-fire", "state-hospitals", "social-services"]
    stack(o, "line_workers_comp_total", "Workers' Compensation, FY19-FY25",
          [("Highway Patrol", t.loc["chp"], BLUE), ("CAL FIRE", t.loc["cal-fire"], ORANGE),
           ("State Hospitals", t.loc["state-hospitals"], GREEN), ("Social Services", t.loc["social-services"], PURPLE),
           ("All other", rest(t, *big), GRAY)], note=KEPT + NOTE)
    r = t / s.reindex(t.index) * 100
    other = rest(t, *big) / rest(s, *big) * 100
    lines(o, "line_workers_comp_per_100_salary", "Workers' Compensation per $100 of Salaries, FY19-FY25",
          [("Highway Patrol", r.loc["chp"], BLUE), ("CAL FIRE", r.loc["cal-fire"], ORANGE),
           ("State Hospitals", r.loc["state-hospitals"], GREEN), ("Social Services", r.loc["social-services"], PURPLE),
           ("All other", other, MUTED)], "dollars", "${:.1f}", note=KEPT + NOTE)
    return {"workers comp": t, "hidden at most": hid, "per 100": pd.concat([r.loc[big], other.to_frame("other").T])}


def paper(o):
    po = by_dept("account_category_1", "Postage")
    pr = by_dept("account_category_1", "Printing")
    stack(o, "line_paper_postage", "Postage Spending, FY19-FY25",
          [("EDD", po.loc["edd"], ORANGE), ("State Controller", po.loc["state-controller"], GREEN),
           ("Franchise Tax Board", po.loc["franchise-tax-board"], PURPLE),
           ("All other", rest(po, "edd", "state-controller", "franchise-tax-board"), BLUE)])
    stack(o, "line_paper_printing", "Printing Spending, FY19-FY25",
          [("General Services", pr.loc["general-services"], GOLD), ("All other", rest(pr, "general-services"), BLUE)])
    pam, h1 = account("Pamphlets, Leaflets, Brochures")
    pap, h2 = account("Photocopy Paper")
    return {"postage": po, "printing": pr, "pamphlets": pam, "paper": pap,
            "hidden at most": pd.DataFrame({"pam": h1, "paper": h2}).T}


def vehicles(o):
    t = by_dept("account_sub_category", "Vehicle Ops excl Insur & Depr")
    rep, h1 = account("Vehicle Maintena & Repair Svcs")
    gas, h2 = account("Gasoline")
    ins, h3 = account("Insurance - Vehicle")
    stack(o, "line_vehicles_total", "Vehicle Operations, FY19-FY25",
          [("CAL FIRE", t.loc["cal-fire"], ORANGE), ("Highway Patrol", t.loc["chp"], BLUE),
           ("All other", rest(t, "cal-fire", "chp"), GRAY)], note="Excludes insurance and purchases. " + NOTE)
    lines(o, "line_vehicles_repair_fuel", "Vehicle Repair and Gasoline, FY19-FY25",
          [("Repair: CAL FIRE", rep.loc["cal-fire"] / 1e6, ORANGE), ("Repair: all other", rest(rep, "cal-fire") / 1e6, BLUE),
           ("Gasoline: all", gas.sum() / 1e6, GREEN)], "$ million", "${:.0f}M", note=KEPT + NOTE)
    return {"vehicle ops": t, "repair": rep, "gasoline": gas, "vehicle insurance": ins,
            "hidden at most": pd.DataFrame({"rep": h1, "gas": h2, "ins": h3}).T}


def technology(o):
    t = by_dept("account_category_1", "Information Technology")
    m, h1 = account("IT Services - Software Maint")
    sub, h2 = account("Info Tech Service-Subscription")
    big = ["edd", "cal-fire", "chp"]
    stack(o, "line_technology_total", "Information Technology Spending, FY19-FY25",
          [("EDD", t.loc["edd"], ORANGE), ("CAL FIRE", t.loc["cal-fire"], GOLD),
           ("Highway Patrol", t.loc["chp"], GREEN), ("All other", rest(t, *big), BLUE)])
    dc = by_dept("account_category_1", "Consolidated Data Centers")
    lines(o, "line_technology_kinds", "Software Upkeep, Subscriptions and Data Centers, FY19-FY25",
          [("Software maintenance", m.sum() / 1e6, BLUE), ("Subscriptions", sub.sum() / 1e6, ORANGE),
           ("State data centers", dc.sum() / 1e6, GREEN)], "$ million", "${:.0f}M", note=KEPT + NOTE)
    return {"technology": t, "software maintenance": m, "subscriptions": sub, "data centers": dc,
            "hidden at most": pd.DataFrame({"maint": h1, "sub": h2}).T}


def consulting(o):
    t = by_dept("account_category_1", "Consulting & Professional Svcs")
    pay = by_dept("account_category_1", ["Salaries & Wages", "Staff Benefits"])
    two = ["developmental-services", "social-services"]
    stack(o, "line_consulting_total", "Consulting and Professional Services, FY19-FY25",
          [("Developmental Services", t.loc[two[0]], ORANGE), ("Social Services", t.loc[two[1]], PURPLE),
           ("All other", rest(t, *two), BLUE)], "billion")
    lines(o, "line_consulting_ratio", "Consulting per Dollar of Salaries and Benefits, FY19-FY25",
          [("All departments", t.sum() / pay.sum(), ORANGE), ("Without the two", rest(t, *two) / rest(pay, *two), BLUE)],
          "dollars", "${:.2f}", note="The two are Developmental Services and Social Services. " + NOTE)
    return {"consulting": t, "payroll": pay, "all other": rest(t, *two), "payroll other": rest(pay, *two),
            "ratio all": t.sum() / pay.sum(), "ratio other": rest(t, *two) / rest(pay, *two)}


def cancels(o):
    ds = by_dept("account_category_1", "Departmental Services")
    rec = by_dept("account_category_1", "Internal Cost Recovery")
    stack(o, "line_cancels_total", "Departmental Services and Internal Cost Recovery, FY19-FY25",
          [("Departmental services", ds.sum(), BLUE), ("Internal cost recovery", rec.sum(), ORANGE)],
          note="Labels show the net of the two. " + NOTE)
    k = {"Interagency consulting": by_dept("account_sub_category", "Interdepartmental"),
         "State data centers": by_dept("account_category_1", "Consolidated Data Centers"),
         "Central administration": by_dept("account_category_1", "Central Administrative Svcs")}
    stack(o, "line_cancels_interagency", "Payments From One State Department to Another, FY19-FY25",
          [(n, t.sum(), col) for (n, t), col in zip(k.items(), [BLUE, GREEN, PURPLE])],
          note="State rent and other interagency lines are not shown. " + NOTE)
    pair = pd.DataFrame({"services": ds[2025], "recovery": rec[2025]}).fillna(0)
    pair = pair[pair.recovery < -1e6]
    ag, h1 = account("Legal - Attorney General")
    idc, h2 = account("Indirect Distributed Cost")
    return {"departmental services": ds, "recovery": rec, "net": ds.sum() + rec.sum(), **k,
            "interagency sum": sum(t.sum() for t in k.values()),
            "FY25 pairs": pair, "pairs within 5%": int(((pair.services + pair.recovery).abs() < 0.05 * -pair.recovery).sum()),
            "attorney general": ag, "indirect distributed": idc, "hidden at most": pd.DataFrame({"ag": h1, "idc": h2}).T}


def blank(o):
    t = by_dept("account_category_1", "")
    prog = by_dept("program_description", "")
    tot, _ = totals()
    big = t.index[:3].tolist()
    nm = c.names()
    stack(o, "line_blank_total", "Spending With No Account Category, FY19-FY25",
          [(nm[s].replace("Department of ", "").replace("Employment Development Department", "EDD"), t.loc[s], col)
           for s, col in zip(big, [BLUE, ORANGE, GREEN])] + [("All other", rest(t, *big), GRAY)])
    lines(o, "line_blank_program_share", "Share of Spending With No Program Label, FY19-FY25",
          [("No program label", prog.sum() / tot.sum() * 100, BLUE)], "% of spending", "{:.1f}%")
    return {"no category": t, "no program": prog, "unmapped accounts": rows("account_description_1").query("account_description_1 in @NEW").pivot_table(
                index="account_description_1", columns="fy", values="sum", aggfunc="sum"),
            "no program share": prog.sum() / tot.sum() * 100}


def june(o):
    d = pd.concat([pd.read_csv(c.DATA / s / "by_period.csv").assign(slug=s) for s in panel()])
    d["fy"] = d.fiscal_year_begin.astype(int)
    d = d[d.fy.isin(YEARS)]
    m = d.pivot_table(index="accounting_period", columns="fy", values="sum", aggfunc="sum")
    n = d.pivot_table(index="accounting_period", columns="fy", values="count", aggfunc="sum")
    q = d.pivot_table(index=["slug", "fy"], columns="accounting_period", values="sum", aggfunc="sum").fillna(0)
    share = q.div(q.sum(axis=1), axis=0) * 100
    med = share.groupby("fy").median()
    months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    fig, ax = c.axes("Median Department's Share of Spending by Month, FY25")
    vals = med.loc[2025].tolist()
    ax.bar(range(12), vals, width=0.65, color=[ORANGE if i == 11 else BLUE for i in range(12)])
    for i, v in enumerate(vals):
        ax.text(i, v + 0.15, f"{v:.1f}%", ha="center", va="bottom", fontsize=9, color=c.INK)
    ax.axhline(100 / 12, color=MUTED, linewidth=0.8, linestyle="--")
    ax.set_xticks(range(12), months)
    ax.set_ylabel("% of the year's net spending")
    c.save(fig, o / "line_june_median_share.png", "Dashed line: an even twelfth, 8.3%. " + NOTE)
    stack(o, "line_june_total", "Spending Booked in June, FY19-FY25", [("June", m.loc[12], ORANGE)], "billion")
    js = share[12].unstack("fy")
    return {"month $": m, "month count": n, "median share": med, "June share by department": js,
            "June share of all": m.loc[12] / m.sum() * 100, "June share of entries": n.loc[12] / n.sum() * 100,
            "departments over 25%": (js > 25).sum()}


def funds(o):
    col = "fund_description_1"
    d = rows(col)
    d = d[(d["sum"] != 0) & ~d[col].isin(["(other)", ""])]
    t = d.pivot_table(index=col, columns="fy", values="sum", aggfunc="sum").reindex(columns=YEARS)
    n = t.notna().sum()
    x = t[2025].dropna().sort_values(ascending=False)
    bins = [("Below zero", x < 0), ("$0 to $1M", (x >= 0) & (x < 1e6)), ("$1M to $10M", (x >= 1e6) & (x < 1e7)),
            ("$10M to $100M", (x >= 1e7) & (x < 1e8)), ("$100M to $1B", (x >= 1e8) & (x < 1e9)), ("$1B or more", x >= 1e9)]
    counts = pd.Series({k: int(b.sum()) for k, b in bins})
    fig, ax = c.axes("Funds by Net Spending, FY25")
    ax.bar(range(6), counts.values, width=0.65, color=BLUE)
    for i, v in enumerate(counts.values):
        ax.text(i, v + 2, str(v), ha="center", va="bottom", fontsize=9, color=c.INK)
    ax.set_xticks(range(6), counts.index, fontsize=9)
    ax.set_ylabel("number of funds")
    c.save(fig, o / "line_funds_by_size.png", NOTE)
    per = d[d.fy == 2025].groupby("slug").size().sort_values(ascending=False)
    top = per.head(10)[::-1]
    fig, ax = c.axes("Departments Drawing on the Most Funds, FY25")
    ax.grid(False)
    ax.barh(range(10), top.values, color=BLUE, height=0.65)
    for i, v in enumerate(top.values):
        ax.text(v + 0.6, i, str(v), va="center", fontsize=9, color=c.INK)
    nm = c.names()
    ax.set_yticks(range(10), [nm[s] for s in top.index], fontsize=9)
    ax.set_xlabel("number of funds with spending")
    c.save(fig, o / "line_funds_per_department.png", NOTE)
    both = t[2019].notna() & t[2025].notna()
    shared = d[d.fy == 2025].groupby(col).slug.nunique().sort_values(ascending=False)
    return {"fund count": n, "size bins": counts, "top funds": t.sort_values(2025, ascending=False).head(12),
            "smallest": x[x > 0].tail(12), "per department": per.head(12),
            "median funds per department": per.median(), "one fund only": int((per == 1).sum()),
            "top 10 share %": x.head(10).sum() / x.sum() * 100, "under $10M sum": x[(x > 0) & (x < 1e7)].sum(),
            "under $1M sum": x[(x > 0) & (x < 1e6)].sum(), "net": x.sum(), "GF+Fed": x.head(2).sum() / x.sum() * 100,
            "in both years": int(both.sum()), "gone": int((t[2019].notna() & t[2025].isna()).sum()),
            "new": int((t[2019].isna() & t[2025].notna()).sum()), "used by one": int((shared == 1).sum()), "shared": shared.head(8)}


POSTS = [overtime, travel, facilities, utilities, health, opeb, workers_comp, paper, vehicles,
         technology, consulting, cancels, blank, june, funds]


def show(key, v):
    print(f"-- {key}")
    if isinstance(v, pd.DataFrame):
        money = v.abs().max().max() > 5000
        if v.shape[1] == 7 and money and v.shape[0] > 13:
            print(f"   {len(v)} departments; up FY19-FY25: {(v[2025] > v[2019]).sum()}, down: {(v[2025] < v[2019]).sum()}")
            v = pd.concat([v.head(12), v.sum().to_frame("TOTAL").T])
        print((v / 1e6 if money else v).round(2 if money else 1).to_string())
    elif isinstance(v, pd.Series):
        money = v.abs().max() > 5000
        print((v / 1e6 if money else v).round(3).to_string())
    else:
        print(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("posts", nargs="*", help="only these, by function name (default: all)")
    ap.add_argument("--out", type=Path, default=c.OUT)
    ap.add_argument("--check", action="store_true", help="print the figures")
    args = ap.parse_args()
    c.style()
    print(f"{len(panel())} departments")
    for f in POSTS:
        if args.posts and f.__name__ not in args.posts:
            continue
        found = f(args.out)
        if args.check:
            print(f"\n==== {f.__name__}")
            for k, v in found.items():
                show(k, v)


if __name__ == "__main__":
    main()
