---
title: "California Counts: The Line With No Name"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - line-items
  - data-quality
---

# The Line With No Name

## State departments recorded $2,916.4 million in FY25 with the category left blank, and four new account codes explain nearly all of it

The most useful thing a public ledger does is sort. It puts salaries with salaries and rent with rent, so that a reader can start with thirty-odd categories instead of hundreds of accounts. In FY19 every department in this data had a category for essentially every dollar. By FY25, $2,916.4 million had none. The blank is now larger than the state's entire rent, travel, postage and utilities lines combined.

## The Topline: A Blank That Grew From Nothing

![Spending with no account category, FY19-FY25](images/line_blank_total.png)

Spending with no category recorded $0.0 million in FY19, $0.1 million in FY20, $421.7 million in FY21, $298.8 million in FY22, $1,948.4 million in FY23, $1,435.2 million in FY24 and $2,916.4 million in FY25. Three departments recorded most of the FY25 figure. The Department of Social Services recorded $1,139.9 million, the State Water Resources Control Board $889.7 million and the Public Utilities Commission $566.3 million. The blank is not limited to them, though, and 87 departments had at least some.

## Four Codes Without a Home

The amounts turn out to have names one level down. The more detailed account descriptions show that four codes account for 99.9% of the FY25 blank. None of the four appears in the saved totals for FY19 or FY20.

| Account, as labeled | First year | FY25 |
|---|---|---|
| Grnt&Subven-Other Msc Pmts&Svc | FY21 | $1,832.5 million |
| Loan Principal Disbursements | FY25 | $842.1 million |
| Info Tech Service-Subscription | FY22 | $170.4 million |
| Right-to-use SBITA-Amortizable | FY22 | $69.4 million |

My reading is that the state added accounts to its books and no one added them to the table that assigns categories on the public site. Nothing appears to have been hidden, and the entries are all there. They simply fall through the sorting.

The effect on anyone using the categories is real. The blank includes $1,832.5 million of grants that are missing from the "Grants and Subventions" total of $228,483.1 million. It includes $842.1 million in loans, nearly all of it at the Water Board. An earlier installment, [[the-water-board-is-also-a-bank|The Water Board Is Also a Bank]], looked at that side of the department's work. It also includes the software subscriptions that [[renting-the-software|Renting the Software]] had to add back by hand.

## The Other Blank Is Shrinking

![Share of spending with no program label, FY19-FY25](images/line_blank_program_share.png)

A second kind of blank is moving the right way. Every entry can also carry a program, which says what the money was for. In FY19 about 25.2% of spending had no program label. The share peaked at 34.4% in FY20 and was 13.8% in FY25.

In dollars that is still $65.3 billion. The Employment Development Department recorded $26.8 billion of it, about 41%, and most of the decline since FY20 follows the end of pandemic unemployment benefits. It would be generous to call it a labeling campaign.

## The Tension: Small Error or Slow Decay?

The critical read is that a transparency site loses value quietly. No one announces that a category has stopped being complete, and a reader comparing FY25 with FY19 would see grants and technology understated without any warning. The oldest of these gaps has been open since FY21.

The generous read is that this is a small and fixable problem in a remarkable resource. The missing amounts are about 0.6% of the total, the detailed labels are intact, and the state publishes enough that an outside reader could find the gap and name its cause.

## What the Data Doesn't Show

This data does not show why the categories are blank, and my explanation is an inference from which codes are affected. The saved totals treat a missing label as blank without distinguishing an empty field from one the source left out. The departments of Corrections and Rehabilitation, Transportation, Motor Vehicles and Water Resources do not publish department spending files on the portal, so they are missing from every figure here. FY25 figures may still change as year-end entries post.

If someone at Open FI$Cal reads this, the fix may be four rows in a lookup table. That would put about $2.9 billion back where a curious person could find it.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Figures cover the 132 departments with files for every year from FY19 through FY25, leaving out the Department of Rehabilitation, whose FY19 is only partly recorded. Files retrieved December 12, 25 and 26, 2026; the [department aggregates with checksums](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments) let anyone re-download and check a figure, and `scripts/open_fiscal/lines.py` reproduces the totals and charts. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-fifteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
