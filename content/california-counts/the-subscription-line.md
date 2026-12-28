---
title: "California Counts: The Subscription Line"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - cloud-software
---

# The Subscription Line

## An account for software subscriptions that no department used before FY22 reached $462.9 million in FY25, most of it at the Department of Technology, and part of its rise looks like charges moved over from data center accounts

A growing share of the software any large organization uses is rented by the year rather than bought, from email and file storage to whole case management systems hosted by a vendor. In Open FI$Cal those charges appear as "Info Tech Service-Subscription," an account that does not show up in any department's files before FY22. The data shows it spreading through the ledgers in two steps, and suggests that some of what it now records was booked under other names before.

## The Topline: From Nothing in Two Steps

![Software subscriptions, 133 departments combined, FY19-FY25](images/theme_software_subscriptions_total.png)

The 133 departments with files for every year recorded nothing on this line from FY19 through FY21. They recorded $36.2 million in FY22, $48.8 million in FY23, $142.4 million in FY24 and $174.8 million in FY25. The FY24 increase, about $93.6 million, was the largest of any year.

Across all units, 12 recorded something on the line in FY22, 24 in FY23, 68 in FY24 and 76 in FY25. The first year was mostly one department: the Franchise Tax Board recorded $29.3 million of the FY22 total, about 81.0%, with Planning and Research next at $3.0 million.

## Who Leads

![Software subscriptions: top departments, FY25](images/theme_software_subscriptions_top.png)

Across all 169 units with FY25 data, the line came to $462.9 million. The California Department of Technology recorded $287.0 million, about 62.0% of it, up from $0.8 million in FY24, a jump an earlier installment described from that department's side ([[the-state-rents-its-software-now|The State Rents Its Software Now]]). It has no FY19 file, so it is not in the combined chart, which is why that chart shows less than half the FY25 total. Every other unit together recorded $175.9 million.

After the Department of Technology came the Franchise Tax Board at $31.8 million, the Governor's Office of Emergency Services at $20.5 million and Public Health at $18.4 million. Only four units recorded $10 million or more, and the top five held about 79.2% of the total.

## New Spending or a New Name?

A new account can mean new spending or old spending relabeled, and the ledgers suggest both. In the 133 departments, "IT Services - Software Maint," "Software" and the older, generic "Subscriptions" together recorded $499.8 million in FY22, $566.9 million in FY23, $586.8 million in FY24 and $563.1 million in FY25. They kept growing while the new line appeared, so in total it is not a renaming of them. The 42 departments other than Technology that first used the new account in FY24 added $87.9 million to it, while their other three software lines rose from $342.4 million to $364.9 million.

Department by department the picture is mixed. At Child Support Services, software maintenance fell from $8.2 million in FY22 to $0.4 million in FY24 as subscriptions reached $6.0 million. At Emergency Services, "Software" fell from $27.5 million in FY22 to $2.0 million in FY25 while subscriptions were $15.5 million in FY24 and $20.5 million in FY25. The Franchise Tax Board is the opposite case: its other software lines barely moved when its subscription line opened at $29.3 million.

The clearest match is with a different account. Ten departments saw their "Consolidated Data Centers" charges fall by more than $1 million between FY23 and FY24, and all ten began recording subscriptions in FY24. Their data center charges fell by $38.6 million in total, and their subscriptions rose by $43.2 million. Public Health's data center charges went from $28.3 million to $16.5 million, and to a negative $0.9 million in FY25, as its subscriptions reached $21.6 million. Consumer Affairs went from $7.2 million to $0.3 million, with $3.4 million in subscriptions. My reading is that part of the FY24 step is a change in how charges for centrally hosted services are labeled, though the files do not say so ([[the-data-center-bill|The Data Center Bill]]).

## The Tension: A Recurring Bill With a New Label

The critical read is that a line that went from nothing to $462.9 million in four years is a recurring obligation, and rented software comes back every year at whatever price the next renewal sets. Most of it sits in one department that serves the others, so no single client ledger shows the full commitment.

The generous read is that some of this is not new money. Where the subscription line rose, data center and software lines often fell, and renting hosted software can replace hardware the state would otherwise buy, house and depreciate. A dedicated account also makes the cost easier to see than it was when the same spending was spread across older labels.

## What the Data Doesn't Show

These are unaudited accounting totals, and they do not name vendors, products or contract terms. The combined chart adds only the 133 departments with files for every year from FY19 through FY25, while the ranking chart covers all 169 units with FY25 data. The repo's saved aggregates keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small subscription charges in large departments can be missed and totals are best read as lower bounds. Account labels are truncated and recoded between years, which is the whole difficulty with this line; the matches described here are timing and size, not documented transfers. Some units, including the CSU campuses, the UC entry and the Lottery, record nearly everything in one interface account and show nothing here. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files.

When a state moves from owning its tools to renting them, its books change shape before its habits do. This line is the first place in the ledgers where that move can be measured, and it is already hard to tell which part is a new commitment and which is an old one under a new name.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/software-subscriptions.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-seventeenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
