"""Print the figures a California Counts post draws on, for one department.

Usage: python scripts/open_fiscal/factsheet.py SLUG [TOP]

Reads the aggregates under data/open-fiscal/departments/<slug>/ and prints, in
$ million with one decimal, the total per fiscal year and the largest values
per fiscal year for each category column, plus the manifest's file list. Every
figure in a post should be one of these numbers or arithmetic on them.
"""
import json
import sys
from pathlib import Path

import pandas as pd

slug = sys.argv[1]
TOP = int(sys.argv[2]) if len(sys.argv) > 2 else 8
d = Path("data/open-fiscal/departments") / slug
m = json.loads((d / "manifest.json").read_text())
print(f"# {m['name']} ({m['bu']}): {len(m['files'])} files, {len(m['errors'])} errors")
for f in m["files"]:
    print(f"  {f['file']} retrieved {f['retrieved'][:10]} rows {f['rows']} unparsed {f['unparsed_amounts']}")
t = pd.read_csv(d / "by_fy.csv").sort_values("fiscal_year_begin")
print("\n## Total ($M, transactions)")
for _, r in t.iterrows():
    print(f"  FY{int(r.fiscal_year_begin) % 100:02d}: {r['sum'] / 1e6:,.1f}  ({int(r['count']):,})")
for col in ["account_type_1", "account_category_1", "account_sub_category", "account_description_1",
            "fund_group_1", "fund_description_1", "program_description", "sub_program_description",
            "budget_reference_description_1"]:
    p = d / f"by_fy_{col}.csv"
    if not p.exists():
        continue
    c = pd.read_csv(p, keep_default_na=False)
    c[col] = c[col].replace("", "(blank)")
    w = c.pivot_table(index=col, columns="fiscal_year_begin", values="sum", aggfunc="sum").fillna(0) / 1e6
    w = w.reindex(w.abs().sum(axis=1).sort_values(ascending=False).index).head(TOP)
    w.columns = [f"FY{int(y) % 100:02d}" for y in w.columns]
    print(f"\n## {col} ($M)")
    print(w.round(1).to_string())
