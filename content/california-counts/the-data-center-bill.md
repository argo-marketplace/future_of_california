---
title: "California Counts: The Data Center Bill"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - data-centers
---

# The Data Center Bill

## Charges for the state's consolidated data centers were about 2% lower in FY25 than in FY19 across 133 departments, while their total spending rose by half and fewer of them paid anything at all

Many departments run their systems on servers in shared state data centers rather than in rooms of their own, and pay for the hosting, storage and network services through charges grouped under the account category "Consolidated Data Centers." My understanding is that the Department of Technology runs those centers and bills the departments that use them. Across seven years of ledgers, the bill barely moved, while the list of departments paying it got shorter.

## The Topline: Flat for Seven Years

![Consolidated data center charges, 133 departments combined, FY19-FY25](images/theme_data_centers_total.png)

The 133 departments with files for every year recorded $184.8 million in FY19, $171.7 million in FY20, $164.8 million in FY21, $179.4 million in FY22, $218.0 million in FY23, $196.5 million in FY24 and $181.0 million in FY25. FY25 was about 2.1% below FY19, and the FY23 peak was only about 18% above it.

Over the same years these departments' total spending rose about 51%. For every $1,000 they spent, about 59 cents went to data center charges in FY19 and about 38 cents in FY25. The number of departments in the combined total that recorded a positive charge fell from 67 in FY19 to 48 in FY25.

## Who Leads

![Consolidated data center charges: top departments, FY25](images/theme_data_centers_top.png)

Every unit with data center charges in FY25 also has files for every year, so the ranking and the combined total agree: $181.0 million. The Employment Development Department recorded $50.7 million, about 28.0%. Then came the Controller at $17.9 million, Industrial Relations at $16.7 million, State Hospitals at $15.2 million, Social Services at $12.4 million and Child Support Services at $11.8 million. Those six held about 68.9% of the total, and the top ten about 84.1%. Twenty units recorded at least $1 million.
## Who Stayed and Grew

The Employment Development Department's charges went from $25.5 million in FY19 to $38.1 million in FY20, between $30.3 million and $36.5 million over the next three years, $44.7 million in FY24 and $50.7 million in FY25, about 1.99 times the FY19 figure. Child Support Services went from $0.7 million to $11.8 million, about 15.8 times, with most of the step in FY22 and FY23. The Controller went from $10.4 million to $17.9 million and Industrial Relations from $9.7 million to $16.7 million.

Without the Employment Development Department, the rest of the combined total fell from $159.3 million in FY19 to $130.3 million in FY25. The bill held flat because a few large users grew while others left.

## Who Left the Bill

The departures came in two waves. The first was early: the Highway Patrol recorded $12.9 million in FY19, $0.4 million in FY20 and nothing after that, and CAL FIRE went from $3.3 million in FY19 to nothing or almost nothing in every later year.

The second came in FY24. Ten departments saw their data center charges fall by more than $1 million from FY23 to FY24, by $38.6 million in total, and all ten began recording "Info Tech Service-Subscription" that year, together $43.2 million ([[the-subscription-line|The Subscription Line]]). Public Health went from $28.3 million in FY23 to $16.5 million in FY24 and a negative $0.9 million in FY25. Consumer Affairs went from $7.2 million to $0.3 million and the Water Resources Control Board from $5.0 million to under $0.5 million.

Negative entries are a sign of the same churn. Six units recorded net negative data center charges in FY25, the largest being Health Care Services at negative $2.8 million and Public Health at negative $0.9 million. These are accounting entries, reversals or transfers, not income.

## The Tension: Consolidation or Exit?

The critical read is that a central service whose customer list shrinks from 67 departments to 48 while the bill stays flat is a service whose fixed costs are being spread over fewer payers. The Employment Development Department now carries more than a quarter of the total by itself. If departments that left now pay for hosting under another label, the state may be paying for overlapping capacity, which this line cannot show.

The generous read is that a flat nominal bill over seven years, in a period when the same departments' spending rose by half, is a cost that fell sharply in relative terms. Departments that left may have moved to cheaper or more flexible services, and the FY24 shift lines up closely with a new subscription account rather than with new spending.

## What the Data Doesn't Show

These are unaudited accounting totals, measured here by account category rather than by individual account, and they do not say what services were bought or how much computing capacity each department used. The combined chart adds only the 133 departments with files for every year from FY19 through FY25; the ranking chart covers all 169 units with FY25 data. The repo's saved aggregates keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small charges in large departments can be missed and totals are best read as lower bounds. Account labels are truncated and recoded between years, and the subscription match above is one of timing and size, not a documented transfer. Units that record nearly everything through one interface account, including the CSU campuses, the UC entry and the Lottery, show nothing here. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files.

A shared data center is a bet that one provider can serve many departments more cheaply than each could serve itself. The ledgers show the bet still paying for a core of large users and quietly losing others, and they leave open whether the state is consolidating its computing or slowly dispersing it again.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/data-centers.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-eighteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
