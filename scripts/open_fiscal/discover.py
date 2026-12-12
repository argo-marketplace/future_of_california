"""Find the download links on Open FI$Cal.

The download pages build their file lists in the browser, so the links are not
in the HTML a plain fetch sees. This script fetches each page and every script
or JSON file it references on the same host, one level deep, and records every
URL that looks like a data file. It writes:

  data/open-fiscal/discovery/links.json   every data-file URL found, with where
  data/open-fiscal/discovery/pages/*.txt  the fetched page and script text, so a
                                          person can see how the lists are built

Stdlib only. Run: python scripts/open_fiscal/discover.py
"""
import hashlib, json, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://open.fiscal.ca.gov/"
START = [
    "dept_spending_transaction.html",
    "dept_vendor_transaction.html",
    "monthly_spending_transaction.html",
    "monthly_vendor_transaction.html",
    "download-expenditures.html",
    "datasets.html",
    "included_dept.html",
    "learning-center/included-departments.html",
]
UA = "future-of-california-data-bot/0.1 (+https://github.com/argo-marketplace/future_of_california)"
OUT = Path("data/open-fiscal/discovery")
FILE_RE = re.compile(r"""["'(=\s]([^"'()\s<>]+?\.(?:zip|csv|xlsx?|json|txt))(?=["')\s?#])""", re.I)
REF_RE = re.compile(r"""(?:src|href)\s*=\s*["']([^"']+?\.(?:js|json)(?:\?[^"']*)?)["']""", re.I)
URLISH_RE = re.compile(r"""["']((?:https?://|/|\./|\.\./)?[A-Za-z0-9_\-./%]+?\.(?:js|json))["']""", re.I)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace"), r.headers.get("Content-Type", "")


def slug(url):
    p = urllib.parse.urlparse(url).path.strip("/").replace("/", "__") or "index"
    return re.sub(r"[^A-Za-z0-9_.\-]", "_", p)[:120]


def main():
    (OUT / "pages").mkdir(parents=True, exist_ok=True)
    seen, queue, files, errors = set(), [(urllib.parse.urljoin(BASE, s), 0) for s in START], {}, {}
    while queue:
        url, depth = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        try:
            text, ctype = get(url)
        except Exception as e:  # record and move on; a missing page is a finding
            errors[url] = repr(e)
            continue
        (OUT / "pages" / (slug(url) + ".txt")).write_text(text)
        for m in FILE_RE.finditer(text):
            f = urllib.parse.urljoin(url, m.group(1))
            files.setdefault(f, set()).add(url)
        if depth < 2:
            for rx in (REF_RE, URLISH_RE):
                for m in rx.finditer(text):
                    ref = urllib.parse.urljoin(url, m.group(1))
                    if urllib.parse.urlparse(ref).netloc.endswith("fiscal.ca.gov") and ref not in seen:
                        queue.append((ref, depth + 1))
        time.sleep(1)
    out = {
        "retrieved": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pages_fetched": sorted(seen - set(errors)),
        "errors": errors,
        "files": [{"url": f, "found_on": sorted(src)} for f, src in sorted(files.items())],
    }
    # The download tables are filled from "pointer" CSVs on Azure blob storage.
    # Save each one (it is the index of downloadable files) and add its links.
    (OUT / "pointers").mkdir(exist_ok=True)
    for f in [f for f in list(files) if f.lower().endswith("pointer.csv")]:
        try:
            text, _ = get(f)
        except Exception as e:
            errors[f] = repr(e)
            continue
        (OUT / "pointers" / f.rsplit("/", 1)[-1]).write_text(text)
        for m in re.finditer(r"https?://[^\s,\"'<>]+", text):
            files.setdefault(m.group(0), set()).add(f)
    out["files"] = [{"url": f, "found_on": sorted(src)} for f, src in sorted(files.items())]
    out["errors"] = errors
    (OUT / "links.json").write_text(json.dumps(out, indent=1))
    print(f"pages {len(seen) - len(errors)}, errors {len(errors)}, file links {len(files)}")


if __name__ == "__main__":
    sys.exit(main())
