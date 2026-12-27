---
title: "California Counts: The Contribution That Paused"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - line-items
  - retiree-health
---

# The Contribution That Paused

## State departments set aside $397.6 million for retiree health care in FY24 and $73.4 million in FY25, a drop of 82% in one year

Some of the most consequential lines in a budget have the least inviting names. "OPEB Employer Contribution" stands for other post-employment benefits, which in practice means health care for retired state workers. It is money set aside today for a bill that arrives decades from now. Across 132 departments it grew into a $397.6 million habit by FY24, and then in FY25 most of it stopped.

## The Topline: A Plateau With Two Cliffs

![Employer contributions to retiree health, FY19-FY25](images/line_opeb_total.png)

The account recorded $23.4 million in FY19, $111.3 million in FY20, $331.0 million in FY21, $343.0 million in FY22, $372.3 million in FY23, $397.6 million in FY24 and $73.4 million in FY25. The first cliff goes up. In FY20 only 4 departments in the saved totals recorded a contribution, and in FY21 the number was 131. The second goes down. In FY25 the dollars fell by $324.2 million even though 119 departments still recorded something.

The Highway Patrol shows the drop plainly, going from $46.6 million in FY24 to $3.9 million in FY25. State Hospitals went from $34.8 million to $1.7 million, and the Franchise Tax Board from $15.1 million to $1.2 million.

Outside this data, my understanding is that the state's 2025 labor agreements, reached while the budget was short, temporarily suspended these contributions along with other changes to pay. The timing matches. The FY19 and FY20 figures are harder to read, since the state had begun prefunding retiree health before then. Contributions in those years may have been recorded somewhere other than in each department's own books.

## The One Department That Kept Going

![Retiree health contributions per $100 of salaries, FY19-FY25](images/line_opeb_per_100_salary.png)

The Employment Development Department does not follow the pattern. It recorded $99.9 million in FY20, before most departments recorded anything, and $54.6 million in FY25, after most had nearly stopped. That is about 74% of the FY25 total from a single department. For every $100 of salaries, EDD recorded about $7.06 in FY25, and every other department combined recorded about $0.13, down from $2.39 the year before.

The data does not explain the difference. EDD is funded largely by the federal government, and it may be accruing retiree costs under different rules, but that is a guess.

## The Tension: Relief Now, Interest Later

The critical read is that this is the easiest kind of cut to make because no one feels it. No office closes and no check shrinks. The promise to pay for retirees' health care stays the same size, and the money that would have been invested toward it is not there to grow. California spent years building the habit of paying ahead, and this line shows how quickly it can be set aside.

The generous read is that a pause is what a reserve is for. If the alternative was layoffs or deeper pay cuts, skipping a contribution for a year or two is a defensible trade, especially if it was bargained openly with the employees whose benefits are at stake. Prefunding is a choice many public employers never made at all.

## What the Data Doesn't Show

This data does not show the size of the state's retiree health liability, the balance already saved or what employees contributed from their own pay. It does not say whether or when contributions will resume. The state also pays for current retirees' premiums, which are not in this account. The departments of Corrections and Rehabilitation, Transportation, Motor Vehicles and Water Resources do not publish department spending files on the portal, so they are missing from every figure here. The saved totals keep each department's 60 largest accounts, so up to $11.6 million in FY19 and $7.9 million in FY25 could be missing. FY25 figures may still change as year-end entries post.

A skipped payment toward a distant bill leaves almost no trace in the year it is skipped. The trace will be in the later years, and the people who read those ledgers may not know which line to look for.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Figures cover the 132 departments with files for every year from FY19 through FY25, leaving out the Department of Rehabilitation, whose FY19 is only partly recorded. Files retrieved December 12, 25 and 26, 2026; the [department aggregates with checksums](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments) let anyone re-download and check a figure, and `scripts/open_fiscal/lines.py` reproduces the totals and charts. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-eighth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
