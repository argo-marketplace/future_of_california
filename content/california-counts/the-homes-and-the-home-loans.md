---
title: "California Counts: The Homes and the Home Loans"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-8955
  - veterans
---

# The Homes and the Home Loans

## CalVet's ledger holds two departments in one: a home loan fund that swings by hundreds of millions, and veterans homes whose costs climb steadily on the General Fund

The California Department of Veterans Affairs, known as CalVet, helps veterans claim the benefits they have earned, runs residential care homes for older and disabled veterans, and makes home loans. An earlier installment, [[veterans-debt-owed|The Debt Owed]], looked at the services veterans receive. This one reads CalVet's own ledger in Open FI$Cal, and the ledger shows two very different operations sharing one department code.

## The Topline: A Jump in FY20

![Department of Veterans Affairs total spending, FY19-FY25](images/veterans_affairs_total_spending.png)

CalVet recorded $751.7 million in FY19, $1,041.2 million in FY20, $986.6 million in FY21, $833.2 million in FY22, $991.1 million in FY23, $971.7 million in FY24 and $939.6 million in FY25. FY25 was 25% above FY19.

Most of the movement comes from one fund. The "Vetrns Farm&Home BldgFd Of1943" fund recorded $297.4 million in FY19, $562.9 million in FY20, $219.3 million in FY22 and $362.5 million in FY25. It was 54.1% of the department's spending in FY20, 26.3% in FY22 and 38.6% in FY25. Of the $289.5 million rise in total spending from FY19 to FY20, $265.5 million was this fund. Outside this data, my understanding is that it finances the CalVet home loan program.

The loan side is hard to see into. An account labeled "SCO Inbound Interface Dept Exp" moves nearly in step with the fund, at $357.5 million in FY25, and spending with no program code was $378.7 million that year. The sub-program labeled "Farm and Home Loans to Veteran" recorded just $3.8 million.

## The Homes

![Department of Veterans Affairs spending by category, FY19-FY25](images/veterans_affairs_category_mix.png)

The steadier half of CalVet is care. The sub-program "Care of Sick and Disabled Vete" grew from $416.0 million in FY19 to $501.5 million in FY25, about 21%, and was 53.4% of FY25 spending. Two program lines carry the homes. "Veterans Home of California at" went from $276.6 million to $332.4 million, about 20%, and "Veterans Home of California-Gr" from $92.9 million to $106.5 million, about 15%. Because FI$Cal cuts labels short, any home whose name begins "Veterans Home of California at" lands on the same line, so the file cannot separate them.

The General Fund pays for most of this. It contributed $458.8 million in FY19 and $533.1 million in FY25, about 16% more, and 56.7% of the FY25 total. Personal services rose from $326.1 million to $392.1 million, about 20%, with permanent civil service earnings going from $181.9 million to $219.7 million.

## Buildings and Bonds

A "Design Build" account, negligible in FY19 and FY20, recorded $47.9 million in FY21, $71.6 million in FY22, $106.3 million in FY23, $64.9 million in FY24 and $6.5 million in FY25, $297.2 million in all. The "Public Buildings Constr Fund" paid $304.2 million over the same five years. The file does not say which buildings these were.

General obligation bond payments appear from FY21. Principal and interest together were $76.8 million that year and $69.0 million in FY25, with interest alone rising from $17.6 million to $36.3 million. Each year they are matched exactly by negative entries under a program labeled "DSP Reimbursements", so they net to zero in the total. These are accounting entries: CalVet records the payments and an offsetting reimbursement, and the file does not show where the reimbursement comes from. A separate line, "Debt Service - Other", held near $25 million every year, from $26.3 million in FY19 to $25.4 million in FY25.

## The Tension: Lender or Caregiver?

The critical read is that CalVet's total says little about CalVet's work. The largest single year-to-year jump in the file was the loan fund, and the loan fund's spending runs through one interface account with almost no program detail. Meanwhile the two home lines together cost close to a fifth more than they did in FY19, and the file offers no way to tell whether that bought more care, more residents or simply higher wages.

The generous read is that each half is doing what it was built to do. Loan activity should rise and fall with veterans' demand for loans, and money lent is largely money meant to come back. The homes grew at a steady pace with no sharp spikes, which is what a stable care operation should look like, and roughly $300 million in design build work suggests the state has been investing in facilities rather than letting them age.

## What the Data Doesn't Show

These are unaudited, accounting-level records of inputs, not outcomes. They do not show how many veterans live in the homes, the quality of their care, or how many loans CalVet made and how those loans performed. Most of the loan fund's activity carries no program code. Truncated labels blur the costs of individual homes. FY19 and FY20 include large program lines labeled "Unsched Items of Approp Cat 11", "Unsched Items of Approp Cat 12" and "Unsched Items of Approp Cat 13" that net to zero each year and that I could not interpret. FY25 figures may still change as year-end entries post.

CalVet shows how a department's total can be driven by the part of it the public can see least. The veterans homes are the visible, steady cost; the loan fund is the volatile one, and judging how well the state serves veterans would take records this ledger was never designed to hold.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 8955, Department of Veterans Affairs, FY19 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/veterans-affairs/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-fourth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
