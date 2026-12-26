---
title: "California Counts: The Lump-Sum Commission"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-8830
  - law
---

# The Lump-Sum Commission

## Every dollar the Law Revision Commission records sits in one interface account, and the yearly amount roughly doubled from FY20 and FY21 to FY23 through FY25

The California Law Revision Commission studies the state's statutes and recommends changes to the Legislature and the governor. Outside this data, my understanding is that much of its work is on technical bodies of law, such as probate or civil procedure, where the goal is clearer and more consistent rules. Its ledger in Open FI$Cal begins in FY20 and is one of the barest in this series: in every year, essentially all spending sits in a single account. It can still show how much, and that amount has roughly doubled.

## The Topline: A Step in FY23

![California Law Revision Commission total spending, FY20-FY25](images/law_revision_total_spending.png)

The commission recorded $1.3 million in FY20, $1.6 million in FY21, $0.8 million in FY22, $2.9 million in FY23, $3.1 million in FY24 and $2.9 million in FY25. Measured before rounding, FY25 was about 122% above FY20. The FY23 through FY25 years averaged $2.9 million, about twice the $1.5 million average of FY20 and FY21.

The FY22 low is an accounting entry, not a lean year. July 2022 records negative $0.8 million in 12 transactions, and the other eleven months total $1.6 million, about the same as FY21. My reading is that the July entry reverses amounts booked the year before, but the file does not say.

Spending arrives in lumps. Most months record between about $90,000 and $250,000, but November 2023 recorded $0.6 million and April 2026 $0.7 million.

## One Account, One Fund

![California Law Revision Commission spending by category, FY20-FY25](images/law_revision_category_mix.png)

The category chart is a single solid bar because there is only one account. "SCO Inbound Interface Dept Exp" holds every dollar in every year, apart from negative $405 in "Refunds to Reverted Approps" in FY23. Earlier installments have read this label as spending passed into FI$Cal from the State Controller's systems rather than recorded account by account. If that holds here, Open FI$Cal sees the commission only as a stream of lump sums, with no split between salaries, rent, contracts or anything else.

The General Fund pays everything. The budget references add one detail. In FY23 and FY24, part of the money came through a second line, "BA State Operation-Support0011," at $0.7 million in three transactions and $1.0 million in six. In FY25 that line is gone and the regular "BA State Operations-Support001" alone carries $2.9 million, about 42% more than it did in FY24. My reading is that the larger budget was first funded through a separate appropriation and then folded into the base, but the file does not say so.

## The Tension: Opaque by Design or Unexamined?

The critical read is that a body whose job is to make the law more legible has a ledger that is almost entirely illegible. Its spending roughly doubled, and the state's transparency portal cannot say whether the money went to staff, consultants or rent.

The generous read is that the opacity likely comes from how the commission's books are kept, not from anything it chooses to hide, and that the amounts are small. A step up in FY23 could reflect new study assignments or staff added after years of thin funding, and a commission that cuts years off the cleanup of a body of law may repay its cost many times over.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records inputs, not outcomes. For this commission it shows almost nothing beyond totals: no payroll, no rent, no contracts, no program codes. It does not show what studies the commission completed or which recommendations became law. It does not explain the July 2022 reversal or the second budget line in FY23 and FY24. It cannot say whether the FY23 step was new staff, new work or a change in what passes through the interface. FY25 figures may still change as year-end entries post.

A transparency portal covers what flows through the system behind it. The Law Revision Commission is a reminder that some parts of the state reach that system only as sums passed in from somewhere else, which leaves the question of what the state's capacity to revise its own laws actually costs, line by line, unanswered here.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 8830, California Law Revision Commission, FY20 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/law-revision/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-second installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
