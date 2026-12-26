---
title: "California Counts: The Integrator"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-0531
  - information-technology
---

# The Integrator

## The Office of Systems Integration spends about seven dollars on consultants, nearly all of them outside contractors, for every dollar of its own payroll, and its spending rose about 85% from FY19 to FY25

The Office of Systems Integration manages large technology projects for California's health and human services departments, the kind of statewide systems that counties and caseworkers use to determine eligibility or track cases. An earlier installment, [[state-it-digital-disaster|The Digital Disaster]], described how hard the state finds it to build working systems. This one reads the office's own ledger in Open FI$Cal, which shows a small state payroll beside a much larger contract bill, both paid almost entirely from a single fund that other departments fill.

## The Topline: Up Every Year

![Office of Systems Integration total spending, FY19-FY25](images/systems_integration_total_spending.png)

The office recorded $369.5 million in FY19, $394.8 million in FY20, $465.3 million in FY21, $499.5 million in FY22, $582.0 million in FY23, $647.3 million in FY24 and $683.5 million in FY25. FY25 was about 85% above FY19, and spending rose in every year, by between about 6% and 18% a year.

The number of transactions did not rise with it: 14,545 in FY19 and 14,055 in FY25. The average transaction grew from about $25,400 to about $48,600, which fits a ledger made of fewer, larger contract payments.

## What It Buys: Contractors

![Office of Systems Integration spending by category, FY19-FY25](images/systems_integration_category_mix.png)

One external consulting account, labeled "Administrative," carries most of the office. It recorded $284.3 million in FY19 and $535.3 million in FY25, about 1.9 times as much, and $2,910.7 million over the seven charted years. It was about 77% of total spending in FY19, about 83% in FY24 and about 78% in FY25. The file does not name the vendors or the projects.

The office's own payroll grew more slowly. Personal services went from $46.0 million in FY19 to $73.5 million in FY25, about 60% more, and stayed between about 10% and 13% of spending. For every dollar of personal services the office spent about $6.20 on consulting and professional services in FY19, about $8.10 in FY24 and about $7.30 in FY25.

Equipment rose sharply at the end of the period. "Computers & Computer Equipment" was $4.7 million in FY19, $18.6 million in FY24 and $43.5 million in FY25, about 2.3 times the year before. "Software" went from $1.0 million in FY24 to $7.9 million in FY25. The account "Central Communication - CALNET" fell from $8.0 million in FY19 to $2.1 million in FY25.

Two lines cancel each other. "Internal Cost Recovery" is negative every year, from negative $10.7 million in FY19 to negative $25.8 million in FY25, and "Indirect Distributed Cost" rises by nearly the same amounts. These appear to be accounting entries that spread overhead across the office's projects, not money coming in.

The office also paid "Late Pymt Penalties - GC 927," charges for paying invoices late: $0.2 million in FY19 and $0.6 million in FY24. Small, but a direct record of how promptly it pays its vendors.

## Who Pays: Other Departments

From FY19 through FY21 the fund labeled "California Health And Human Se" paid every dollar, and in each year since it has paid more than 99%. The General Fund appears only from FY22, at $2.0 million in FY25. Outside this data, my understanding is that this fund is filled by payments from the departments whose systems the office manages, which draw in turn on state, county and federal money. On that reading the office is a pass-through in a different sense from a grant agency: money comes in from client departments and goes out to vendors, and the office's own work is the supervision between the two.

## The Tension: Smart Buyer or Thin Layer?

The critical read is that a state office with about $74 million in payroll is overseeing more than half a billion dollars a year in contract work it cannot easily see into, and the ratio has widened. A contract bill about seven times the payroll suggests that most of the people doing the work are contractors, which makes it hard for the state to keep the knowledge of how its own systems work, a recurring concern about state technology projects.

The generous read is that this is what the office is for. Building large systems with permanent state staff would take years of hiring, and a dedicated office that knows how to buy and manage technology is, outside this data, a remedy often proposed for state IT. Spending grew steadily rather than in lurches, which suggests planned project work, not crisis spending.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records inputs, not outcomes. It does not name the projects, the vendors or the client departments. No spending carries a program code. It does not show whether systems were delivered on time, on budget or at all. It does not show the federal share behind the client departments' payments. The jump in computer equipment in FY25 is not explained. FY25 figures may still change as year-end entries post.

The office's ledger reads as a picture of how California builds software: a small public team between department money and private vendors. Whether that team is large enough to know what it is buying is the question the books cannot answer.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 0531, Office of Systems Integration, FY19 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/systems-integration/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-twenty-third installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
