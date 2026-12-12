"""Download one department's Open FI$Cal spending files and write aggregates.

Usage: python scripts/open_fiscal/pull.py BU SLUG "NAME"
       python scripts/open_fiscal/pull.py --plan   (prints the departments in
       request.csv that still need pulling, as JSON, for the workflow matrix)

The file list comes from discovery/pointers/DepartmentSpendingTransactionPointer.csv
(written by discover.py). Each file is streamed to disk, read in chunks, summed,
and deleted, so a multi-gigabyte department fits on a runner. Writes, under
data/open-fiscal/departments/<slug>/:

  manifest.json      every file read: URL, retrieval time, sha256, bytes, rows
  by_fy.csv          total amount and transaction count per fiscal year
  by_fy_<col>.csv    the same per value of each category column below
  by_period.csv      amount per fiscal year and accounting period (month)

Raw files are not committed. The manifest's sha256 lets anyone re-download a
file and check a figure. Needs pandas.
"""
import csv, hashlib, json, os, re, sys, tempfile, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

UA = "future-of-california-data-bot/0.1 (+https://github.com/argo-marketplace/future_of_california)"
ROOT = Path("data/open-fiscal")
POINTER = ROOT / "discovery/pointers/DepartmentSpendingTransactionPointer.csv"
FY, AMT, PERIOD = "fiscal_year_begin", "monetary_amount", "accounting_period"
DIMS = ["account_type_1", "account_category_1", "account_sub_category", "account_description_1",
        "fund_group_1", "fund_description_1", "program_description", "sub_program_description",
        "budget_reference_description_1"]
TOP = 60  # values kept per year per column; the rest are summed as "(other)"


def department_files(bu):
    rows = csv.DictReader(open(POINTER))
    pat = re.compile(rf"^Spending_{re.escape(bu)}_.+_FY\d+\.csv$")
    return sorted((r["FileName"], r["Download"]) for r in rows if pat.match(r["FileName"]))


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    h, n = hashlib.sha256(), 0
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=900) as r, open(dest, "wb") as f:
                while chunk := r.read(1 << 22):
                    n += len(chunk)
                    h.update(chunk)
                    f.write(chunk)
            return h.hexdigest(), n
        except Exception:
            if attempt == 3:
                raise
            h, n = hashlib.sha256(), 0
            time.sleep(10 * (attempt + 1))


def add(acc, key, frame):
    acc[key] = frame if key not in acc else pd.concat([acc[key], frame])


def pull(bu, slug, name):
    out = ROOT / "departments" / slug
    out.mkdir(parents=True, exist_ok=True)
    files = department_files(bu)
    manifest = {"bu": bu, "name": name, "files": [], "errors": {}}
    acc = {}
    with tempfile.TemporaryDirectory() as tmp:
        for fname, url in files:
            dest = Path(tmp) / fname
            try:
                sha, size = fetch(url, dest)
                retrieved = datetime.now(timezone.utc).isoformat(timespec="seconds")
                header = pd.read_csv(dest, nrows=0).columns.tolist()
                use = [c for c in [FY, AMT, PERIOD, *DIMS] if c in header]
                rows = bad = 0
                for chunk in pd.read_csv(dest, usecols=use, dtype=str, chunksize=500_000,
                                         keep_default_na=False, encoding_errors="replace"):
                    chunk[AMT] = pd.to_numeric(chunk[AMT].str.replace(r"[$,]", "", regex=True), errors="coerce")
                    bad += int(chunk[AMT].isna().sum())
                    rows += len(chunk)
                    add(acc, "by_fy", chunk.groupby(FY)[AMT].agg(["sum", "count"]))
                    if PERIOD in chunk:
                        add(acc, "by_period", chunk.groupby([FY, PERIOD])[AMT].agg(["sum", "count"]))
                    for c in DIMS:
                        if c in chunk:
                            add(acc, c, chunk.groupby([FY, c])[AMT].agg(["sum", "count"]))
                    # keep the running tables short
                    for k in list(acc):
                        acc[k] = acc[k].groupby(level=list(range(acc[k].index.nlevels))).sum()
                manifest["files"].append({"file": fname, "url": url, "retrieved": retrieved, "sha256": sha,
                                          "bytes": size, "rows": rows, "unparsed_amounts": bad,
                                          "columns": header})
            except Exception as e:
                manifest["errors"][url] = repr(e)
            finally:
                if dest.exists():
                    os.remove(dest)
            time.sleep(1)
    for k, frame in acc.items():
        g = frame.groupby(level=list(range(frame.index.nlevels))).sum().reset_index()
        if k in DIMS:
            g["rank"] = g.groupby(FY)["sum"].rank(ascending=False, method="first")
            rest = g[g["rank"] > TOP].groupby(FY)[["sum", "count"]].sum().reset_index()
            rest[k] = "(other)"
            g = pd.concat([g[g["rank"] <= TOP].drop(columns="rank"), rest])
            g = g.sort_values([FY, "sum"], ascending=[True, False])
            g.to_csv(out / f"by_fy_{k}.csv", index=False, float_format="%.2f")
        else:
            g.to_csv(out / f"{k}.csv", index=False, float_format="%.2f")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(f"{slug}: {len(manifest['files'])} of {len(files)} files, errors {len(manifest['errors'])}")
    return 0 if manifest["files"] else 1


def plan():
    todo = []
    for row in csv.DictReader(open(ROOT / "request.csv")):
        m = ROOT / "departments" / row["slug"].strip() / "manifest.json"
        if m.exists() and json.loads(m.read_text()).get("files") and row.get("refresh", "").strip() != "yes":
            continue
        todo.append({"bu": row["bu"].strip(), "slug": row["slug"].strip(), "name": row["name"].strip()})
    print(json.dumps(todo))


if __name__ == "__main__":
    if sys.argv[1:] == ["--plan"]:
        plan()
    else:
        sys.exit(pull(*sys.argv[1:4]))
