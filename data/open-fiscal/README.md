# Open FI$Cal data for California Counts

Sessions that write California Counts posts often cannot reach open.fiscal.ca.gov
directly, so the `Pull Open FI$Cal data` workflow fetches it from GitHub's
runners and commits small aggregates here.

- `request.csv` lists the departments to pull (`bu` is the four-digit business
  unit, `slug` names the folder). Add a row and push to start a run. Put `yes` in
  an optional `refresh` column to pull a department again.
- `discovery/links.json` holds every data-file link found on the download pages,
  with the time it was read. `discovery/pages/` keeps the page text it came from.
- `departments/<slug>/manifest.json` names each file read: its URL, retrieval
  time, sha256 and size, so any figure can be checked against the original.
- `departments/<slug>/by_fy*.csv` and `by_period.csv` are the totals a post
  draws on: per fiscal year (`fiscal_year_begin`, so 2023 is FY 2023-24), per
  account category, fund, program, and month.

- `scripts/open_fiscal/charts.py` redraws every post's chart images in
  `content/california-counts/images/` from these totals. Run it from the repo
  root after a pull (`pip install pandas matplotlib`); `--check` prints the
  figures behind each chart.

Figures are unaudited expenditure data, as Open FI$Cal publishes them.

To draft a post from these files, `python scripts/open_fiscal/factsheet.py <slug>`
prints every total a post can cite. Its charts come from `charts.py` above; set
a department's first charted year in that script's `CHART_START` when the post needs one.

Cross-department theme charts come from the same script:
`python scripts/open_fiscal/charts.py --theme <name> [--check]` reads
`data/open-fiscal/themes/<name>.json` (a column, the values to add up, and a
kind: amount, count, share or ratio) and draws the combined total for the
departments with every year, plus a ranking of departments.
