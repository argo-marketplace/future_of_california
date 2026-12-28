---
title: "California Counts: Rent to the State"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - state-buildings
---

# Rent to the State

## Departments recorded $362.7 million in rent for state-owned buildings in FY25, almost exactly the FY19 figure, but outside the Judicial Branch the line rose 39%

When a department occupies office space that the state itself owns, it generally pays rent for it, and my understanding is that the landlord is usually the Department of General Services, which manages much of the state's office stock. Departments record that rent as "Rent - Bldgs & Grounds (State)." The money stays inside government. In the combined ledgers the line began and ended the period at the same level, and the flat result is the sum of two quite different movements.

## The Topline: Down, Then Back

![Rent paid for state-owned buildings, 133 departments combined, FY19-FY25](images/theme_rent_state_buildings_total.png)

The 133 departments with files for every year recorded $362.4 million in FY19 and $363.8 million in FY20. The line then dropped to $262.2 million in FY21, recovered slowly to $287.9 million in FY22, $280.7 million in FY23 and $329.6 million in FY24, and reached $362.7 million in FY25, about 0.1% above FY19.

For context, rent paid to private landlords by the same departments was $367.1 million in FY19 and $364.7 million in FY25 ([[the-private-landlords|The Private Landlords]]). In both years the state paid about $1.01 in private rent for every dollar of rent to itself. In FY21, after the drop on this line, the ratio was about $1.32.

## Who Leads

![Rent paid for state-owned buildings: top departments, FY25](images/theme_rent_state_buildings_top.png)

Across all 169 units with FY25 data, the line came to $364.5 million. The Franchise Tax Board recorded $49.0 million, about 13.4%. Social Services followed at $30.9 million, Tax and Fee Administration at $26.5 million, Health Care Services at $25.3 million, Public Health at $19.9 million, the Judicial Branch at $19.5 million, the Air Resources Board at $19.4 million and Industrial Relations at $17.0 million. Sixty-three units recorded some state rent and 38 recorded at least $1 million.

Several of the largest payers barely moved. The Franchise Tax Board's rent rose every year from FY19 to FY24, from $43.6 million to $49.2 million, and was $49.0 million in FY25, about 12.3% above FY19. Social Services stayed between $29.6 million and $31.9 million, and Public Health between $19.5 million and $20.5 million.

## The Courts Change Accounts

The FY21 drop is almost entirely one department. The Judicial Branch recorded $115.4 million in state rent in FY19, $99.4 million in FY20 and $28.8 million in FY21, and has stayed near $19.5 million since. In FY21 its state rent fell by $70.6 million while its "Rents and Leases" account rose by $80.1 million, from $67.4 million to $147.5 million. The timing and size point to a recoding of the same payments into a broader account, though the file does not say so.

The same kind of move shows up elsewhere. CAL FIRE's state rent fell from $18.1 million in FY20 to $4.0 million in FY21, its private rent from $14.4 million to $3.8 million, and its "Rents and Leases" line went from nothing to $30.0 million. Tax and Fee Administration went the other way in FY24, as "Rents and Leases" fell from $12.0 million to $0.6 million and its state rent rose from $3.0 million to $21.5 million.

## Growth Everywhere Else

Set the Judicial Branch aside and the rest of the combined total rose from $246.9 million in FY19 to $343.2 million in FY25, about 39.0%. Some of that is new tenants. The Air Resources Board recorded no state rent in FY19 and $19.4 million in FY25, while its private rent fell from $6.4 million to nothing. Industrial Relations went from $1.0 million to $17.0 million, most of it from FY22 on. Housing and Community Development went from $0.5 million to $9.9 million and the State Library from nothing to $8.8 million. Moves into state-owned buildings, or out of leased space, would produce this pattern, but the ledgers record only the payments.

## The Tension: A Flat Line That Isn't

The critical read is that the headline figure hides a 39% increase in what most departments pay the state for space, a cost that held steady or rose for most of the largest payers. Because the payment moves between state accounts, a rising line can also mean that the cost of running state buildings is being recovered through tenants' budgets, where it reads as an operating expense rather than a building cost.

The generous read is that money paid on this line stays in government, and a department that pays the state for space is usually not paying a private landlord for it. Departments moving from private leases into state space, as the Air Resources Board's two lines suggest, would raise this line while lowering the other, which is the direction a state trying to use its own buildings would want.

## What the Data Doesn't Show

These are unaudited accounting totals, and they do not show which buildings, how many square feet or what rate per foot. Adding departments together counts money twice wherever one pays another, which is exactly what this line records. The combined chart adds only the 133 departments with files for every year from FY19 through FY25, and the ranking chart covers all 169 units with FY25 data. The repo's saved aggregates keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small rent lines in large departments can be missed and totals are best read as lower bounds. Account labels are truncated and recoded between years; the 133 also recorded $400.5 million on the broader "Rents and Leases" account in FY25, which this measure leaves out. Units that book nearly everything through one interface account, including the CSU campuses, the UC entry and the Lottery, show nothing here, and Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files.

Rent to the state is the state paying itself, and it still says something about capacity: where departments sit, how much space they hold and who carries the cost of keeping public buildings open. The ledgers show the payments clearly and leave the buildings themselves out of view.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/rent-state-buildings.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-nineteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
