---
title: "California Counts: The Other Lawyers"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - legal-services
---

# The Other Lawyers

## Legal payments outside the Attorney General swung between $61.2 million and $129.9 million and ended FY25 about 29% below FY19, with the courts and one tax-reporting account making up most of it

Not every legal dollar the state spends goes to the Attorney General. Departments also pay private law firms, pay attorney fees ordered by courts or agreed in settlements, and make payments to attorneys that must be reported to tax authorities. Open FI$Cal records these in three accounts: "Legal - Other Than Attorney Ge," "Legal - Attorney Fees" and "Attorney Pymts - IRC 6045(f)." Added together they are a smaller and much less predictable line than the Attorney General's bills, and less of it pays for the state's own lawyering than the label suggests.

## The Topline: No Trend, Only Swings

![Outside legal services and attorney fees, 133 departments combined, FY19-FY25](images/theme_outside_legal_total.png)

The 133 departments with files for every year recorded $106.0 million in FY19, $61.2 million in FY20, $66.6 million in FY21, $129.9 million in FY22, $103.8 million in FY23, $109.5 million in FY24 and $75.2 million in FY25. FY25 was about 29% below FY19.

The three accounts behave differently.

| Account | FY19 | FY22 | FY25 |
|---|---|---|---|
| "Legal - Other Than Attorney Ge" | $22.3M | $51.0M | $9.7M |
| "Legal - Attorney Fees" | $48.4M | $37.6M | $42.8M |
| "Attorney Pymts - IRC 6045(f)" | $35.3M | $41.3M | $22.8M |

The first, which most closely matches the idea of hiring a private firm, is the smallest in FY25 and the most erratic. Its FY22 peak is mostly one department: the High-Speed Rail Authority recorded $40.1 million there that year, after $12.6 million in FY19 and nothing in the two years between.

## Two Departments Make Most of It

![Outside legal services and attorney fees: top departments, FY25](images/theme_outside_legal_top.png)

All 169 units with FY25 data recorded $75.4 million. The Judicial Branch recorded $26.1 million and General Services $21.1 million, together about 63%. Social Services followed with $5.8 million, then Education with $2.4 million and the Controller's Office with $2.3 million. Seventy-nine units recorded something, and 11 recorded more than $1 million.

General Services' entire amount is in "Attorney Pymts - IRC 6045(f)," a label that refers to the federal rule for reporting payments made to attorneys. It recorded $32.1 million in FY19, $48.6 million in FY24 and $21.1 million in FY25. My understanding, from outside this data, is that such payments often go to a claimant's attorney when the state pays a claim or settlement, and that General Services handles many of those claims for other departments. If so, this money pays the lawyers who sued or claimed against the state, not the state's own counsel. The file does not say.

The Judicial Branch's amount is almost all "Legal - Attorney Fees," which went from $12.1 million in FY19 to $26.1 million in FY25, about twice as much. My understanding is that courts pay for appointed counsel in some kinds of cases, which would fit, but the account carries no detail. [[the-courts-lean-on-the-general-fund|The Courts Lean on the General Fund]] read the rest of the branch's ledger.

## Who Cut

Without the courts and General Services, the other departments recorded $59.4 million in FY19 and $28.1 million in FY25, a little under half. Several of the largest FY19 payers nearly disappeared. The Department of Finance recorded $12.5 million in attorney fees in FY19, $1.7 million in FY20 and nothing for the next three years. The Public Utilities Commission went from $10.0 million to $1.9 million in attorney fees. High-Speed Rail recorded $0.6 million in FY25. Social Services moved the other way, from $0.5 million in FY19 to $5.8 million in FY25.

One FY25 line is negative: the California School Finance Authority recorded about negative $33,000, an accounting entry.

## The Tension: Hired Help or Paid Claims?

The critical read is that the state cannot see its own outside legal costs from these accounts. Most of the money is fees and reportable attorney payments whose purpose is not recorded, a single large case can double a year, and the part that clearly means hiring outside firms is small and lumpy. If settlements and court-ordered fees sit here, the line measures losses in court as much as purchases of legal help.

The generous read is that the state hires very little outside counsel, and less now than in FY19. The Attorney General billed departments about $1.85 for every dollar recorded in these three accounts in FY25, up from about $1.10 in FY19 ([[the-attorney-generals-clients|The Attorney General's Clients]]). That suggests legal work is shifting toward the state's own lawyers, and the swings mostly track individual cases rather than a habit of contracting out.

## What the Data Doesn't Show

The accounts do not name firms, cases, claimants or courts, and do not separate settlements from legal services. The combined chart adds the 133 departments with files for every year from FY19 through FY25; the ranking covers all 169 units with FY25 data. The repo's saved aggregates keep each department's 60 largest values per year and fold the rest into "(other)," so small legal payments in large departments may be missing, and the totals should be read as lower bounds. Account labels are truncated and can be recoded between years. The CSU campuses, the UC entry and the Lottery book nearly everything in one interface account, and Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files. Settlements and judgments may also be paid from accounts outside this theme.

A government's legal costs come in two kinds: what it pays to defend and enforce its decisions, and what it pays when it loses. These files blur the two, and a state that wanted to know whether its legal exposure is growing would need a clearer line between them.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/outside-legal.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-fifteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
