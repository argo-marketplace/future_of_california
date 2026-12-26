---
title: "California Counts: The One-Line University"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-6440
  - higher-education
---

# The One-Line University

## The University of California's entry in the state ledger is a single account line, about 96% General Fund, that grew about 52% from FY20 to FY25

The University of California runs the state's public research universities and their medical schools. An earlier installment, [[uc-research-engine|The Research Engine]], looked at the research the system produces. This one reads UC's entry in Open FI$Cal, which begins in FY20 and records $5,478.6 million in FY25. As far as I can tell, that entry is the state's own payments to the university, not the university's whole budget, and the ledger reads like a series of large checks rather than the accounts of an institution.

## The Topline: Steady Growth, One Dip

![University of California total spending, FY20-FY25](images/university_of_california_total_spending.png)

The entry recorded $3,614.1 million in FY20, $4,688.7 million in FY21, $4,382.7 million in FY22, $5,137.9 million in FY23, $5,114.2 million in FY24 and $5,478.6 million in FY25. FY25 was about 52% above FY20 and about 17% above FY21.

The money arrives in large, regular amounts. The file holds only 467 to 724 transactions a year, an average of $7.6 million each in FY25. In that year no month recorded less than $380.6 million, and December, the sixth month of the fiscal year, recorded $637.1 million.

The FY22 dip is partly accounting. Nine budget references numbered "BA State Operation-Support0011" through "BA State Operation-Support0019" netted to negative $167.3 million in FY22 and positive $111.6 million in FY23, and July of FY22 was negative $65.5 million overall. These look like entries reversed and posted again, though the file does not say what they were.

## One Account, One Payer

![University of California spending by category, FY20-FY25](images/university_of_california_category_mix.png)

The category chart is a single solid bar because nearly every dollar sits in one account, "SCO Inbound Interface Dept Exp," under "Other Items of Expense." The only other line is "Refunds to Reverted Approps," negative $0.2 million in FY22 and FY23. There are no salaries, no consulting contracts and no purchases. My understanding is that the label marks entries that reach FI$Cal from the State Controller's systems, and that UC keeps its own books outside the state's accounting system, so the state sees only what it sends.

The General Fund paid $3,482.4 million in FY20 and $5,240.4 million in FY25, about 50% more, and between about 96% and 97% of the total in every year. The rest comes from earmarked funds. The Lottery education fund, spelled "CA STATE LOTTERY EDUCAITON" in the file, rose from $45.8 million in FY20 to $58.8 million in FY25. "MEDICAL RESEARCH PROGRAM ACCT," ran between $33.4 million and $57.1 million. "GRADUATE MEDICAL EDU ACCOUNT," swung from $2.7 million in FY20 to $70.8 million in FY21, $3.3 million in FY22 and $84.7 million in FY24, then $28.8 million in FY25. A new fund, "Health Care Oversight Acctblty," appears in FY25 at $52.1 million. Several earmarked accounts, including two for cancer and tobacco research, recorded negative entries in FY22, which are accounting adjustments rather than income.

The California State University's entry (business unit 6610) is a useful contrast. From FY20 through FY24 it nets to slightly below zero every year, because in four of those five years an entry of $146.6 million to $210.3 million was posted and reversed the following month. In FY25 the pattern repeated, but a final entry of $143.8 million from the General Fund stayed on the books.

## The Tension: Oversight or Autonomy?

The critical read is that one of the state's largest General Fund commitments arrives in the public ledger with no detail at all. A reader can see that support rose by about half in five years but cannot see whether it paid for enrollment, salaries, medical training or buildings. The CSU entry, which shows almost nothing until FY25, suggests the two systems are not even recorded the same way.

The generous read is that this is what the ledger should show. My understanding is that UC has wide independence under the state constitution and publishes its own audited financial statements, so the state's books record what the state controls: the money it hands over. Steady growth in that support, with few swings beyond accounting reversals, is what a predictable funding relationship looks like.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records the state's payments, not the university's spending. It does not show tuition, federal research grants, medical center revenue or private gifts. It does not split the money by campus, purpose or student. Almost nothing carries a program code. The entry begins in FY20, so earlier years cannot be compared. The FY22 reversals are unexplained, and FY25 figures may still change as year-end entries post.

UC is a case where the state's transparency portal is accurate and still uninformative, because the state's ledger stops where the university's begins. Whether that boundary serves public oversight depends on how well the two sets of books can be read together, and this file alone cannot answer that.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 6440, University of California, FY20 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/university-of-california/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-seventy-second installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
