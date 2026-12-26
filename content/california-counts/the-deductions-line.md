---
title: "California Counts: The Deductions Line"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-5175
  - child-support
---

# The Deductions Line

## About three quarters of what Child Support Services records is two large lines the file does not explain, and the program underneath them now costs about $1.1 billion a year and grew about 25% from FY17 to FY25

The Department of Child Support Services oversees the local agencies that establish paternity, set child support orders and collect payments from parents who owe support. An earlier installment, [[child-support-other-debt|The Other Debt]], looked at the debts and collections side of that system. This one reads the department's ledger in Open FI$Cal, where the headline number, $4,788.6 million in FY25, is mostly made of two lines that do not look like ordinary program spending. Together they account for about 76% of it.

## The Topline: Jumps That Aren't Growth

![Department of Child Support Services total spending, FY17-FY25](images/child_support_services_total_spending.png)

The department recorded $916.3 million in FY17, $3,824.7 million in FY18, $1,024.2 million in FY19, $1,796.5 million in FY20, $1,838.3 million in FY21, $4,655.8 million in FY22, $4,697.3 million in FY23, $4,756.2 million in FY24 and $4,788.6 million in FY25.

Two accounts produce the jumps. The first is "Other Deductions (Unspecified)," under the account type "Deductions (Trust, Agency, Fee." It recorded $2,839.9 million in FY18, nothing in FY19 through FY21, and between $2,724.1 million and $2,753.1 million in each year from FY22. A fund labeled "Child Support Payment Trust Fu" records nearly the same amounts in the same years. The data does not say what the line is. My reading, given the fund and the account type, is that it records child support collected from paying parents and passed on to the families owed it, money held in trust rather than spent on the program. Its absence from FY19 to FY21 is unexplained; the files give no sign of where that money was recorded.

The second is "SCO Inbound Interface Dept Exp," which appears in FY20 at $791.2 million and reached $891.9 million in FY25, matched in size by a fund labeled "Child Support Services Advance." The file gives no detail behind it. The program "Unscheduled Items of Approp" is about the size of the two lines combined, $3,646.7 million in FY25.

## The Program Underneath

![Department of Child Support Services spending by category, FY17-FY25](images/child_support_services_category_mix.png)

Set those two lines aside and the department looks steady. The sub-program "Child Support Services Program" was $916.1 million in FY17, $1,022.9 million in FY19 and $1,142.1 million in FY25, about 25% above FY17.

Most of it goes out to local agencies. "Local Administration" was $805.9 million in FY17 and $884.5 million in FY25, about 10% more, and its share of the program fell from about 88% to about 77%. The data does not show how the money was divided among counties.

The state office grew faster. Personal services rose from $66.5 million to $97.9 million, about 47%. "Consulting & Professional Svcs" went from $72.9 million in FY17 to $120.5 million in FY24 and $103.8 million in FY25; most of that is interdepartmental, $74.6 million in FY25, but external consulting rose from $6.2 million to $26.4 million.

## Who Pays

Federal funds paid $454.0 million in FY17 and $688.3 million in FY25, about 52% more, and their share of the program rose from about 50% to about 60%. The General Fund paid $293.1 million and $367.8 million, a steady third or so. The fund labeled "Child Support Collections Reco" paid $207.6 million in FY19 and $85.8 million in FY25, about 59% less. Outside this data, my understanding is that the state keeps part of the support collected for families who received public assistance, to recover the cost of that aid, so a shrinking line here could mean the state is keeping less and passing more on to families.

## The Tension: A Collector or a Service?

The critical read is that a ledger in which three quarters of the total is two unexplained lines does not let the public see how much the state spends on child support, or how much it collects. The program's own costs are rising faster in the state office than in the local agencies that do the casework, and external consulting has quadrupled.

The generous read is that the program underneath is stable and mostly federally funded, with growth of about 25% over eight years. If the deductions line is what it appears to be, about $2.7 billion a year is reaching families through the department's books, and the decline in the recovery fund points in the same direction.

## What the Data Doesn't Show

This is unaudited, accounting-level data on inputs, not outcomes. It does not show caseloads, collections per case, the amount owed, or how much reached each family. It does not explain the "Other Deductions (Unspecified)" line, why it is missing from FY19 through FY21, or what the "Child Support Services Advance" fund pays for, and it is possible that the interface line overlaps with other spending. It does not show what counties spent of their own. FY25 figures may still change as year-end entries post.

Child support sits at an odd point in state government, part social service and part collection agency, and this ledger carries both without labeling either. A state that cannot read its own books for a program like this will have trouble judging whether the program works.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 5175, Department of Child Support Services, FY17 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/child-support-services/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-third installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
