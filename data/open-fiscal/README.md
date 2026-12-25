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

Figures are unaudited expenditure data, as Open FI$Cal publishes them.

To draft a post from these files, `python scripts/open_fiscal/factsheet.py <slug>`
prints every total a post can cite, and
`python scripts/open_fiscal/charts.py <slug> "<Department Name>"` draws the two
standard charts into `content/california-counts/images/` (write `<slug>@2020`
to start them at a later year when a department's first years are only partly
recorded). Both need pandas; the charts also need matplotlib.
