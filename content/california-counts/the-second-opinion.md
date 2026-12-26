---
title: "California Counts: The Second Opinion"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-6260
  - special-education
---

# The Second Opinion

## Spending at the State Special Schools Diagnostic Centers rose about 15% from FY19 to FY25, as payroll grew about 38% and the rest of the budget shrank

The State Special Schools Diagnostic Centers are part of the state's special schools system. Outside this data, my understanding is that they assess students with complex disabilities whom local school districts refer to them, and advise families and teachers on how to educate those students. The centers' ledger in Open FI$Cal records $20.5 million in FY25, all of it from the General Fund. The data shows an operation that is almost entirely people.

## The Topline: A Dip, Then Steady Growth

![State Special Schools Diagnostic Centers total spending, FY19-FY25](images/diagnostic_centers_total_spending.png)

The centers recorded $17.9 million in FY19, $14.6 million in FY20, $16.4 million in FY21, $18.2 million in FY22, $18.2 million in FY23, $19.0 million in FY24 and $20.5 million in FY25. FY25 was about 15% above FY19 and about 40% above the FY20 low.

FY19 is high for two reasons. "Special Repairs & Defer Mainte" recorded $3.1 million that year, against $0.7 million to $2.2 million in every later year. And the "Departmental Services" category recorded $0.6 million in FY19, almost all of it an "Indirect Distributed Cost" charge, then negative $0.6 million in FY20, an accounting entry that reads as a reversal. Leaving the repair account out, spending went from $14.8 million in FY19 to $19.6 million in FY25, about 33% more.

The months follow a pattern. July recorded a negative total in every year from FY20 through FY25, as low as negative $2.4 million in FY20, and June was the largest month in every year. These look like year-end accruals posted in June and reversed in July, though the file does not say so.

## What It Buys

![State Special Schools Diagnostic Centers spending by category, FY19-FY25](images/diagnostic_centers_category_mix.png)

Personal services were $12.7 million in FY19 and $17.6 million in FY25, about 38% more, and their share of spending rose from about 71% to about 86%. Salaries and wages rose about 39% and staff benefits about 36%. Health insurance rose about 46%, from $0.9 million to $1.4 million.

The payroll changed labels in FY20, as it did at the Fremont school for the deaf. "Earnings - Perm Civil Svc Empl" fell from $6.3 million to $2.7 million and "Earnings-Exempt/Statutory Empl" rose from $2.0 million to $6.0 million, while total earnings across these and temporary staff went from $8.3 million to $8.7 million. That looks like a reclassification of positions, though the file does not say so. Exempt and statutory earnings reached $8.4 million in FY25.

Operating expenses and equipment fell from $5.1 million to $2.8 million, about 44%, but nearly all of that is the repair account. Outside it, operating costs were $2.0 million in both FY19 and FY25. Within that flat total, a few lines grew: travel went from $0.1 million to $0.2 million, "Internet Service" from under $0.1 million in every earlier year to $0.4 million in FY25, and "Disability Leave - Industrial" to $0.2 million in FY25. "OPEB Employer Contribution" ran about $0.3 million a year from FY21 through FY24 and fell to under $0.1 million in FY25, as it did at the Riverside school for the deaf.

## Who Pays

The General Fund pays for everything, through a single budget reference, "BA State Operations-Support006." Every dollar sits in one program, "Diagnostic Centers," and one sub-program, "Instruction." The file does not separate the centers from one another. In FY25 the centers spent about 39% of what the Riverside school spent.

## The Tension: Specialists or Overhead?

The critical read is that the ledger records a service whose product is assessment as "Instruction," with no way to tell how many students were seen or how long they waited. Payroll now takes about 86 cents of every dollar, and repair spending in FY25 was less than a third of FY19's, while other operating costs did not grow at all.

The generous read is that an assessment service should be mostly specialists' time, and a payroll-heavy budget is what that looks like. Outside the repair spike, spending grew about 33% over six years at a steady pace, and modest growth in travel and internet service fits a team that works with districts and families at a distance as well as in person.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records inputs, not outcomes. It does not show how many students were assessed, how long referrals waited, or what districts did with the recommendations. It does not split spending by center or by type of staff. It does not show what the repairs fixed. The July reversals are unexplained, and FY25 figures may still change as year-end entries post.

The diagnostic centers are a small state service built to help local schools with their hardest cases. Whether a service like this should grow with the demand for it, and whether the state would even know that demand from its own books, is a question this ledger cannot answer.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 6260, State Special Schools Diagnostic Centers, FY19 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/diagnostic-centers/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-eighty-first installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
