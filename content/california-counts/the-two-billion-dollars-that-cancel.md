---
title: "California Counts: The Two Billion Dollars That Cancel"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - line-items
  - internal-accounting
---

# The Two Billion Dollars That Cancel

## State departments recorded $2,210.4 million in departmental services in FY25 and $2,163.8 million in cost recovery, leaving $46.5 million

Every large organization charges itself for things. The payroll office, the lawyers and the executive floor cost money, and someone has to decide which program pays for them. Across 132 state departments, one category recorded $2,210.4 million for this kind of overhead in FY25. Another category recorded $2,163.8 million with a minus sign in front of it. Together they nearly vanish.

## The Topline: A Mirror Image

![Departmental services and internal cost recovery, FY19-FY25](images/line_cancels_total.png)

"Departmental Services" went from $1,627.7 million in FY19 to $2,210.4 million in FY25. "Internal Cost Recovery," which is negative, went from negative $1,699.6 million to negative $2,163.8 million. The net of the two ranged from negative $71.9 million to $56.4 million across seven years.

The match holds inside individual departments. In FY25, 26 departments recorded more than $1 million in cost recovery, and in 21 of them the two figures matched within 5%. The Highway Patrol recorded $293.8 million in services and negative $292.7 million in recovery. The Department of Industrial Relations recorded $239.0 million and negative $237.7 million. The Department of Financial Protection and Innovation matched to within $0.1 million.

My reading is that these departments spread administrative costs across their programs and then subtract the same amount so that nothing is counted twice. The main account on the positive side is called "Indirect Distributed Cost," which fits.

A few departments do not balance. Health Care Services recorded $272.1 million in services and negative $185.3 million in recovery. Public Health recorded $398.8 million and negative $455.1 million. The data does not explain the gaps, and other accounts may hold the difference.

## The Money That Really Does Change Hands

![Payments from one state department to another, FY19-FY25](images/line_cancels_interagency.png)

A different set of lines records one department paying another. Interagency consulting, shared data centers and central administrative charges together went from $1,063.2 million in FY19 to $1,453.1 million in FY25, with a peak of $2,060.5 million in FY24. Two departments drove that peak. Interagency consulting reached $546.1 million at Health Care Services and $359.7 million at CAL FIRE that year, and fell back to $30.3 million and $127.1 million in FY25.

The Attorney General is one of the state's better-known internal vendors. Departments recorded $138.8 million in legal charges from that office in FY25, and the Department of Consumer Affairs, which disciplines licensed professionals, recorded $56.1 million of it.

These payments do not cancel in the public files. When one department pays another, the first records an expense, and the second records its own expense when it spends the money on salaries or supplies.

## The Tension: Good Accounting, Hard Reading

The critical read is that a ledger open to the public should not require the public to know which lines erase each other. A reader who downloads one department's file and sorts by size will find overhead near the top, and only a reader who also looks at the bottom will find the entry that removes it.

The generous read is that this is what careful accounting looks like. Spreading overhead across programs is how the state can charge federal grants and licensing fees for their fair share of administration. The mirror image is a sign that costs were assigned once and then taken back out.

## What the Data Doesn't Show

This data does not show how departments decide which programs bear which overhead, and that decision has real consequences for fee payers and federal grants. The interagency lines shown here are not complete, since state building rent and other charges are recorded elsewhere. The departments of Corrections and Rehabilitation, Transportation, Motor Vehicles and Water Resources do not publish department spending files on the portal, so they are missing from every figure here. The saved totals keep each department's 60 largest accounts, so up to $7.6 million a year in Attorney General charges could be missing.

It is an odd feeling to add up billions of dollars and arrive at almost nothing. In this case the nothing is the point, and it took two columns to see it.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Figures cover the 132 departments with files for every year from FY19 through FY25, leaving out the Department of Rehabilitation, whose FY19 is only partly recorded. Files retrieved December 12, 25 and 26, 2026; the [department aggregates with checksums](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments) let anyone re-download and check a figure, and `scripts/open_fiscal/lines.py` reproduces the totals and charts. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-fourteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
