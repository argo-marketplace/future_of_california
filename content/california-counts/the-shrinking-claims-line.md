---
title: "California Counts: The Shrinking Claims Line"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - claims
---

# The Shrinking Claims Line

## Payments recorded as "Claims Against the State" fell by about 63% from FY19 to FY25, but most of the drop is one board moving its payments to another label

When the state owes someone money for harm or loss, the payment can be recorded in an account called "Claims Against the State." My understanding is that this covers things like reimbursements under compensation programs and settlements of claims filed against departments. Across the ledgers it is a small account used by few departments, and its decline over the period says more about bookkeeping than about how much the state pays out.

## The Topline: A Plateau, Then a Drop

![Claims against the state, 133 departments combined, FY19-FY25](images/theme_claims_against_the_state_total.png)

The 133 departments with files for every year recorded $91.2 million in FY19, $114.0 million in FY20, $102.8 million in FY21 and $116.1 million in FY22. The figure then fell to $56.4 million in FY23, $50.0 million in FY24 and $33.9 million in FY25, about 63% below FY19.

The three pandemic-era years, FY20 through FY22, recorded $332.8 million together. The three years after recorded $140.4 million, well under half.

## Three Departments, Almost All of It

![Claims against the state: top departments, FY19-FY25 combined](images/theme_claims_against_the_state_top.png)

Because claims arrive unevenly, the ranking chart adds up each department's claims over all seven years instead of ranking a single year. Across all 169 units, $564.4 million was recorded in the account from FY19 through FY25, and 36 units recorded something in at least one year. In any one year, only 7 to 12 did.

Three departments account for about 91.8% of the seven-year total. The Department of Education recorded $287.3 million, the Victim Compensation Board $177.7 million and Veterans Affairs $52.8 million. Next came the Commission on Peace Officer Standards and Training at $10.4 million, all of it in FY24 in two transactions, and the Department of Insurance at $5.7 million, mostly $5.4 million in FY24.

## The Board That Changed Labels

The Victim Compensation Board recorded $68.9 million in this account in FY19, $59.6 million in FY20 and $48.7 million in FY21. From FY22 on it recorded almost nothing: $0.2 million in FY23, $0.3 million in FY24, about $16,000 in FY25. At the same moment a line called "Other Special Items of Expense" appears in its books, with $65.1 million in FY22 and $46.1 million in FY25. An earlier installment, [[the-backstop|The Backstop]], read this as a relabeling of the same claim payments, a reading the file does not confirm.

Set the board aside and the account looks different. The other departments recorded $22.3 million in FY19, $54.3 million in FY20, $54.1 million in FY21, $116.1 million in FY22, $56.2 million in FY23, $49.7 million in FY24 and $33.9 million in FY25. By that measure FY25 was about 1.5 times FY19, not a decline.

## Education and the One-Time Years

Education is now the steady user of the account. It recorded $18.1 million in FY19 across 723 transactions, then between $47.6 million and $57.4 million in each year from FY20 to FY23, then $27.2 million in FY24 and $31.5 million in FY25, across 1,748 transactions. The number of entries, often more than 2,000 a year, suggests many small claims rather than a few settlements, though the file does not say what they are.

Most of the remaining swings come from single years. Veterans Affairs recorded $51.4 million in FY22 in 31 transactions and less than $0.6 million in every other year. Leave out the board and Education, and everyone else recorded $4.2 million in FY19, $58.6 million in FY22, $22.4 million in FY24 and $2.4 million in FY25. FY22 and FY24 were large because of those one-time entries at Veterans Affairs, POST, Insurance and the Military Department, which recorded $4.6 million in FY24.

## The Tension: Fewer Claims or Fewer Labels?

The critical read is that an account meant to show what the state pays when it owes people is not a reliable place to look. The largest user moved its payments to a generic label, so the chart's decline is mostly a change in coding, and a reader comparing FY19 to FY25 would draw the wrong conclusion without the board's own ledger in hand.

The generous read is that the account is doing what it should for the departments that use it. Education's entries are frequent and fairly regular, the one-time spikes are visible and traceable to single departments and years, and nothing in these files suggests that claim payments were hidden rather than reclassified.

## What the Data Doesn't Show

The combined chart adds up only the 133 departments with files for every year shown; the ranking chart covers all 169 units and sums all seven years. The repo's saved totals keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small claims in large departments can easily be missed, and these totals are best read as lower bounds. Account labels are truncated and can be recoded between years, as the board's shift shows. The CSU campuses, the UC entry and the Lottery record nearly everything in one interface account and show nothing here. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files. The data does not show how many claims were filed, approved or denied, or who was paid.

How a government pays when it has caused harm is a test of whether its promises hold up in practice. These files can show when payments were made and by whom, and they also show how easily a change of label can make that record harder to read.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/claims-against-the-state.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-thirty-fourth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
