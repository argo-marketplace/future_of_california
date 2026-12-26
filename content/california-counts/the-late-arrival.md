---
title: "California Counts: The Late Arrival"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-5160
  - disability
---

# The Late Arrival

## The Department of Rehabilitation's spending shows up in full detail only from FY24, and that detail shows a mostly federally funded agency that records about half its spending as client services

The Department of Rehabilitation helps people with disabilities prepare for, find and keep jobs, and it funds independent living centers that support people with disabilities in their communities. An earlier installment, [[disability-access-unfinished-ramp|The Unfinished Ramp]], looked at the wider gap in disability employment and access. This one reads the department's own ledger in Open FI$Cal, which turns out to be a story about the books as much as the spending. For four years the department's spending appears as a single line, and only from FY24 can a reader see what it buys.

## The Topline: Growth Behind One Line

![Department of Rehabilitation total spending, FY20-FY25](images/rehabilitation_total_spending.png)

FY18 and FY19 are not usable. FY18 has no entries for its first three months, and in both years the monthly entries are offset by large negative entries in June, negative $114.6 million and negative $318.0 million, so the years net to almost nothing. I treat them as not yet recorded in FI$Cal and start from FY20.

The department recorded $401.7 million in FY20, $405.1 million in FY21, $512.9 million in FY22, $559.0 million in FY23, $495.5 million in FY24 and $630.5 million in FY25. FY25 was about 57% above FY20.

From FY20 through FY23, essentially all of it sits in one account, "SCO Inbound Interface Dept Exp." Outside this data, my understanding is that this label marks spending passed into FI$Cal from the State Controller's systems rather than recorded in FI$Cal account by account, which would explain why no detail appears. The FY24 dip is also an artifact of the books: FY24 includes about negative $131.3 million in accounts that the summary files group as "(other)," and July 2024 alone records negative $84.1 million. Without the "(other)" entries FY24 would be about $626.8 million. My reading is that these reverse entries from the old interface, but the file does not say so.

## What It Buys

![Department of Rehabilitation spending by category, FY20-FY25](images/rehabilitation_category_mix.png)

The category chart is a solid block of "Other Items of Expense" until FY24, when the detail arrives. In FY25 the largest account is "Miscellaneous Client Services," at $327.8 million, about 52% of spending, after $319.6 million in FY24. The file does not break it down. My understanding is that it covers services the department buys for individual clients, such as training, equipment and job coaching.

Personal services were $221.8 million in FY24 and $226.6 million in FY25, about 36% of FY25 spending. Earnings of permanent civil service employees were $128.5 million in FY25 and "Retirement - General" $42.0 million. "Grants & Subventions - Non-Gov" fell from $32.1 million in FY24 to $18.6 million in FY25. Consulting is small, under $10 million in both years.

## Who Pays

Federal funds paid $309.5 million in FY20 and $492.1 million in FY25, about 59% more, and covered between about 77% and 91% of spending in every year from FY20. The General Fund paid $90.7 million in FY20, $35.5 million in FY21 and $135.4 million in FY25; in FY25 federal funds were about 3.6 times the General Fund. Small special funds appear late, including "Deaf & Disabled Telecomm Prg A" at $3.3 million in FY25 and an "Opioid Settlements Fund" that peaked at $2.1 million in FY24.

## The Tension: A Lean Agency or a Hidden One?

The critical read is that a department spending more than $400 million a year was, for four years, effectively a single number in the state's transparency portal. Nobody reading Open FI$Cal could tell how much went to staff, to clients or to grants, and the switch to detailed accounting brought large negative entries that make FY24 hard to interpret.

The generous read is that the detail, now that it exists, looks like what the department says it does. More than half of spending is recorded as client services, payroll is about a third, and federal money pays most of the bill, which suggests the state is drawing down the federal support available to it. Spending grew about 57% from FY20 to FY25, and the department now reports at the same level of detail as others.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records inputs, not outcomes. It does not show how many people the department served, how many found jobs, or how long they kept them. It offers no account detail before FY24, and FY18 and FY19 are effectively missing. "Miscellaneous Client Services" is not broken down, and the negative FY24 entries could not be traced. Most spending carries no program code, and the program lines that do appear include negative entries, such as negative $59.6 million for "Vocational Rehabilitation" in FY24. FY25 figures may still change as year-end entries post.

Transparency portals are only as good as what departments put into them, and here the most basic detail arrived years after the spending did. How many other departments still report through a single interface line is a question worth asking of the state's financial system as a whole.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 5160, Department of Rehabilitation, FY18 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/rehabilitation/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-second installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
