---
title: "California Counts: One Account, Twenty-Two Billion"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - transparency
---

# One Account, Twenty-Two Billion

## In FY25, 29 units recorded $22.0 billion, about 4.4% of what every unit but the Treasurer spent, in a single account that says nothing about what was bought

Most departments in Open FI$Cal break their spending into hundreds of accounts: salaries, rent, contracts, grants. Some record nearly everything in one, "SCO Inbound Interface Dept Exp." My understanding is that the label marks entries that reach FI$Cal from another accounting system rather than being booked in it line by line. Earlier installments found it holding almost all of the University of California's entry, the California State University campuses, the Lottery and the State Compensation Insurance Fund. Read across the ledgers, the account shows how much of the state's spending this series could count but not describe.

## The Topline: A Chart Shaped by a Few Entries

![Spending recorded only in the interface account, 133 departments combined, FY19-FY25](images/theme_interface_account_total.png)

The 133 departments with files for every year recorded $16.2 billion in the interface account in FY19, $5.7 billion in FY20, $12.6 billion in FY21, $13.6 billion in FY22, $8.3 billion in FY23, $8.7 billion in FY24 and $8.5 billion in FY25.

That chart mostly does not show the one-account institutions, because UC, the CSU campuses, the Lottery and the State Fund have files only from FY20 and so are not among the 133. What it shows instead is a handful of very large entries. The Employment Development Department recorded $12,284.1 million in the account in FY19, about 75.7% of that year's figure, and far less in later years. The Franchise Tax Board recorded $8,100.0 million in each of FY21 and FY22 ([[ten-billion-through-the-tax-collector|Ten Billion Through the Tax Collector]]). The State Treasurer's Office recorded $6,854.0 million in FY25, about 80.7% of the year, against a net total for the office of $111.2 million; [[the-year-the-treasurer-spent-less-than-nothing|The Year the Treasurer Spent Less Than Nothing]] found those entries cancelled by negative lines elsewhere in its books.

## The One-Line Institutions

![Spending recorded only in the interface account: top departments, FY25](images/theme_interface_account_top.png)

The ranking chart, which covers all 169 units with FY25 data, shows the other side. After the Treasurer come the University of California at $5,478.6 million, the State Compensation Insurance Fund at $4,216.6 million, the CSU trustees' fiscal management unit at $2,187.3 million and the Lottery at $2,144.3 million.

In FY25, 29 units recorded at least 99% of their spending in this account. They are UC, the State Fund, the Lottery, the Law Revision Commission and 25 CSU units: 23 campuses, the trustees' unit and a separate California State University entry. Together they spent $22,027.6 million. Leaving out the Treasurer, whose entries net away, that was about 4.42% of the $498,144.2 million recorded by all 168 units other than the Treasurer, these 29 included. The CSU units alone spent $10,185.6 million, about 46% of the one-line group; UC, the State Fund and the Lottery were about 54% together. Earlier posts read these ledgers one at a time ([[the-one-line-university|The One-Line University]], [[the-twenty-four-ledgers|The Twenty-Four Ledgers]], [[the-lotterys-one-line-ledger|The Lottery's One-Line Ledger]], [[the-insurer-in-the-ledger|The Insurer in the Ledger]]).

The group grew. Measured the same way, UC, the State Fund, the Lottery and the CSU units recorded $18,571.4 million in the account in FY20 and $22,021.0 million in FY25, about 1.19 times as much.

## The Partial Cases

A few large departments use the account for part of their books. Child Support Services recorded $0.3 million in FY19 and $791.2 million in FY20, and about 18.6% of its FY25 spending sat there. It was about 38.1% of Veterans Affairs' FY25 spending and about 55.3% of the Secretary of State's. Two departments used the account for several years and then stopped: Rehabilitation recorded $402.1 million to $563.3 million a year from FY20 to FY23 and nothing after, and the Department of Technology rose from $425.3 million in FY20 to $1,780.2 million in FY23, then $0.7 million in FY24 and nothing in FY25.

Counting every unit with data in each year except the Treasurer, the interface account held about 5.14% of recorded spending in FY19, 8.20% in FY21 and 4.75% in FY25. Across all 169 units, 46 recorded more than $0.05 million in it in FY25.

## The Tension: Unrecorded or Recorded Elsewhere?

The critical read is that more than $22 billion a year, a sum larger than any single department's spending except four, passes through the state's transparency portal as a single line. A reader can learn from these files how much the University of California or a CSU campus spent and from which funds, and nothing about payroll, contracts or construction.

The generous read is that these are institutions with their own accounting systems, boards and public reports. My understanding is that UC and CSU publish detailed financial statements of their own, and that the State Fund and the Lottery operate more like enterprises than departments. Sending a summary into FI$Cal may be the sensible way to keep the state's books complete without forcing every institution onto one system.

## What the Data Doesn't Show

The combined chart adds up only the 133 departments with files for every year shown, which leaves out the one-line institutions that start in FY20; the ranking chart covers all 169 units with FY25 data. The repo's saved totals keep each department's 60 largest values per year in each column and fold the rest into "(other)," which matters little for an account this large. Account labels are truncated and can be recoded between years. Large one-time entries at EDD and the Franchise Tax Board, and the Treasurer's entries that net away, shape the combined chart far more than the one-line institutions do. Those institutions, in turn, show almost nothing in this series' line-item themes. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files. The data does not show what the one-line institutions bought.

A transparency portal is only as legible as the systems that feed it. Where a university, an insurer or the Lottery reports through one summary line, the state's own window closes and a reader has to go to each institution's separate books, which raises the question of whether a single statewide ledger is still the right goal.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/interface-account.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-thirty-seventh installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
