---
title: "California Counts: The Charter Grant Desk"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-0985
  - charter-schools
---

# The Charter Grant Desk

## The School Finance Authority recorded about 98% of its FY19-FY25 spending as grants, mostly from the General Fund, and one year's jump to $266.0 million came from its main grant line and a new one

The California School Finance Authority is a small state office that helps schools, and charter schools in particular, pay for buildings. Outside this data, my understanding is that its largest program helps charter schools cover the cost of their facilities, alongside federal facilities grants and a revolving loan fund. An earlier installment, [[charter-schools-parallel-system|The Parallel System]], described the charter sector as a whole. The authority's ledger in Open FI$Cal shows a grant channel with a payroll of $1.3 million to $2.2 million a year attached.

## The Topline: Flat, With One Spike

![California School Finance Authority total spending, FY19-FY25](images/school_finance_authority_total_spending.png)

The authority recorded $160.1 million in FY19, $158.6 million in FY20, $190.0 million in FY21, $140.0 million in FY22, $159.2 million in FY23, $266.0 million in FY24 and $162.5 million in FY25. FY25 was about 2% above FY19. FY24 stands alone, about 67% above FY23.

The spike traces to two budget lines. The main grant line, "BA Local Assistance 220," recorded between $129.5 million and $160.0 million in every year from FY19 through FY23, then $213.9 million in FY24, about $68.8 million more than FY23, before returning to $162.9 million in FY25. A new line, "BA Local Assistance 2201," recorded $26.9 million in FY24 and $0.4 million in FY25. Federal grants, under "BA Local Assistance 101," added $19.5 million in FY24, up from $10.0 million.

The timing of payments moved too. Through FY23 the largest month was February or March. In FY24 and FY25 it was November, at $74.4 million and $77.3 million.

## Where the Money Goes

![California School Finance Authority spending by category, FY19-FY25](images/school_finance_authority_category_mix.png)

"Grants and Subventions" made up between about 95% and 98% of spending in every year from FY19 through FY24. In FY25 grants were $166.2 million, more than the year's total, because a negative $6.7 million entry in "Other Items of Expense - Misc," charged to a "Special Deposit Fund," pulled the net down. That accounting entry is the band below zero on the category chart.

Almost all grants are recorded as going to non-government recipients: $155.1 million in FY19 and $166.2 million in FY25. FY20 is the exception. That year $128.2 million was recorded as "Grants and Subventions - Gov" and only $22.7 million as non-government, and FY21 split $15.7 million and $169.1 million. The amounts are in line with other years, so this looks like a change in how recipients were coded for two years rather than a change in who received the money.

A smaller line belongs to the "Charter School Revolving Fund," recorded under "Exp Transfers & Oth Disbur": $3.8 million in FY19 and $5.2 million in FY20, then no more than $1.1 million a year from FY22 on, and $0.4 million in FY25.

The office itself is about 1% of spending. Personal services went from $1.3 million in FY19 to $2.2 million in FY25, about 68% more. "Consulting & Professional Svcs" stayed between $0.5 million and $0.9 million a year.

## Who Pays

The General Fund paid $147.6 million in FY19, $196.0 million in FY23, $188.7 million in FY24 and $164.4 million in FY25. Those FY23 and FY24 figures include a pair of roughly $50 million entries running in opposite directions between the General Fund and a fund labeled "California Student Housing Rev": negative $49.8 million in that fund in FY23 and positive $53.0 million in FY24, each matched by a General Fund entry of about the same size. They read as transfers between funds. Netting them out, the two funds together paid $146.2 million in FY23 and $241.7 million in FY24.

The "Federal Trust Fund" swung widely: $8.3 million in FY19, $25.1 million in FY21, $1.8 million in FY22, $19.7 million in FY24 and $3.2 million in FY25.

## The Tension: A Steady Program or a Single Year?

The critical read is that a program this large is close to a pure transfer, with no recipient named in the public file and an FY24 total that rose by about two-thirds and then fell back. The new FY24 budget line appears and nearly vanishes, and the student housing entries move $50 million into and out of the books without explanation. A reader cannot tell from the ledger what about $100 million more in one year bought.

The generous read is that this is a lean office. For $1.3 million to $2.2 million a year in staff it moves $140.0 million to $266.0 million, and its own costs stay near 1% of the total. One-time money in a single year is how budgets often deliver extra help, and the return to $162.5 million in FY25 suggests the base program is stable.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records inputs, not outcomes. It does not name the schools that received grants, the number of students they serve, or what facilities were paid for. It does not explain the new FY24 budget line or the student housing fund entries. Almost no spending carries a program code. It does not show loans repaid to the revolving fund. FY25 figures may still change as year-end entries post.

A small authority that moves this much money to schools raises a question about how a state checks a grant program it runs at arm's length. The ledger records the payment; whatever accountability follows it lives somewhere else.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 0985, California School Finance Authority, FY19 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/school-finance-authority/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-eighty-fourth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
