"""Download Open FI$Cal department files and write small aggregates.

Reads data/open-fiscal/request.csv (columns: bu, slug, name). For each row it
takes the file links that discover.py found for that business unit, downloads
them, and writes under data/open-fiscal/departments/<slug>/:

  manifest.json        source URL, retrieval time, sha256 and size of every
                       file read, row counts, and the columns each file has
  by_fy.csv            total amount per fiscal year
  by_fy_<column>.csv   amount per fiscal year for each category-like column
                       (top 40 values per year, the rest summed as "(other)")

Raw files are not committed: they are large and the aggregates plus the sha256
let anyone re-download and check a figure. Needs pandas.
"""
import csv, hashlib, io, json, re, sys, tempfile, time, urllib.request, zipfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

UA = "future-of-california-data-bot/0.1 (+https://github.com/argo-marketplace/future_of_california)"
ROOT = Path("data/open-fiscal")
MAX_BYTES = 3 * 1024**3
TOP = 40
AMOUNT_RX = re.compile(r"monetary|amount|amt|expend", re.I)
FY_RX = re.compile(r"fiscal.?year|^fy$|budget.?year|^year$", re.I)
DIM_RX = re.compile(r"account|categ|fund|program|vendor|supplier|descr|type|object|agency|department|org", re.I)


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    h, n = hashlib.sha256(), 0
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
        while chunk := r.read(1 << 20):
            n += len(chunk)
            if n > MAX_BYTES:
                raise RuntimeError("file larger than cap")
            h.update(chunk)
            f.write(chunk)
    return h.hexdigest(), n


def frames(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if name.lower().endswith((".csv", ".txt")):
                    with z.open(name) as fh:
                        yield name, pd.read_csv(io.TextIOWrapper(fh, "utf-8", "replace"), dtype=str, low_memory=False)
                elif name.lower().endswith((".xlsx", ".xls")):
                    with z.open(name) as fh:
                        yield name, pd.read_excel(io.BytesIO(fh.read()), dtype=str)
    elif str(path).lower().endswith((".xlsx", ".xls")):
        yield path.name, pd.read_excel(path, dtype=str)
    else:
        yield path.name, pd.read_csv(path, dtype=str, low_memory=False, encoding_errors="replace")


def department_urls(bu):
    """Spending-file URLs for one business unit, read from the pointer CSV."""
    pointer = ROOT / "discovery/pointers/DepartmentSpendingTransactionPointer.csv"
    if not pointer.exists():
        return []
    code = re.compile(rf"(?<![0-9])0*{int(bu)}(?![0-9])")
    urls = []
    for line in pointer.read_text().splitlines():
        found = re.findall(r"https?://[^\s,\"'<>]+", line)
        name_part = re.sub(r"https?://[^\s,\"'<>]+", "", line)
        file_names = " ".join(u.rsplit("/", 1)[-1] for u in found)
        if found and (re.search(rf"BU_?0*{int(bu)}(?![0-9])", file_names, re.I) or code.search(name_part)):
            urls.extend(found)
    return sorted(set(urls))


def pick(cols, rx):
    return [c for c in cols if rx.search(c)]


def main():
    links = json.loads((ROOT / "discovery/links.json").read_text())["files"]
    rows = list(csv.DictReader(open(ROOT / "request.csv")))
    for row in rows:
        bu, slug = row["bu"].strip(), row["slug"].strip()
        out = ROOT / "departments" / slug
        done = out / "manifest.json"
        if done.exists() and json.loads(done.read_text()).get("files") and row.get("refresh", "").strip() != "yes":
            print(f"{slug}: already pulled, skipping")
            continue
        urls = department_urls(bu)
        out.mkdir(parents=True, exist_ok=True)
        manifest = {"bu": bu, "name": row["name"], "matched_urls": urls, "files": [], "errors": {}}
        parts = []
        with tempfile.TemporaryDirectory() as tmp:
            for url in urls:
                dest = Path(tmp) / url.rsplit("/", 1)[-1]
                try:
                    sha, size = fetch(url, dest)
                    for inner, df in frames(dest):
                        manifest["files"].append({"url": url, "inner": inner, "sha256": sha, "bytes": size,
                                                  "retrieved": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                                  "rows": len(df), "columns": list(df.columns)})
                        df["_source"] = url.rsplit("/", 1)[-1]
                        parts.append(df)
                except Exception as e:
                    manifest["errors"][url] = repr(e)
                time.sleep(2)
        if parts:
            df = pd.concat(parts, ignore_index=True)
            amt = pick(df.columns, AMOUNT_RX)
            fy = pick(df.columns, FY_RX)
            manifest["amount_column"], manifest["fy_column"] = (amt[:1] or [None])[0], (fy[:1] or [None])[0]
            # distinct-value counts so a reader can see what each column holds
            manifest["distinct"] = {c: int(df[c].nunique()) for c in df.columns}
            if amt and fy:
                a, y = amt[0], fy[0]
                df[a] = pd.to_numeric(df[a].str.replace(r"[$,]", "", regex=True), errors="coerce")
                manifest["unparsed_amounts"] = int(df[a].isna().sum())
                df.groupby(y)[a].agg(["sum", "count"]).reset_index().to_csv(out / "by_fy.csv", index=False)
                for c in pick(df.columns, DIM_RX):
                    if c in (a, y) or df[c].nunique() > 50000:
                        continue
                    g = df.groupby([y, c], dropna=False)[a].agg(["sum", "count"]).reset_index()
                    g["rank"] = g.groupby(y)["sum"].rank(ascending=False, method="first")
                    top = g[g["rank"] <= TOP].drop(columns="rank")
                    rest = g[g["rank"] > TOP].groupby(y)[["sum", "count"]].sum().reset_index()
                    rest[c] = "(other)"
                    name = re.sub(r"[^a-z0-9]+", "_", c.lower()).strip("_")
                    pd.concat([top, rest]).sort_values([y, "sum"], ascending=[True, False]).to_csv(
                        out / f"by_fy_{name}.csv", index=False)
            else:
                # columns not recognised: keep a value profile so the next run can be fixed
                prof = {c: df[c].value_counts().head(15).to_dict() for c in df.columns if df[c].nunique() < 500}
                manifest["profile_small_columns"] = prof
        (out / "manifest.json").write_text(json.dumps(manifest, indent=1, default=str))
        print(f"{slug}: {len(urls)} files, {len(manifest['files'])} tables, errors {len(manifest['errors'])}")


if __name__ == "__main__":
    sys.exit(main())
