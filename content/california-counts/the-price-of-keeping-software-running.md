---
title: "California Counts: The Price of Keeping Software Running"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - information-technology
---

# The Price of Keeping Software Running

## Software maintenance charges across 133 departments rose about 2.4 times from FY19 to FY25, and the Employment Development Department alone accounts for close to a quarter of the combined total

Almost every program the state runs, from tax returns to unemployment claims to wildfire dispatch, sits on software that has to be patched, supported and kept under license after it is bought. Departments record those charges as "IT Services - Software Maint," which by my understanding mostly covers vendor support agreements for systems already in place. Read across the departments that publish spending files in Open FI$Cal, the line grew every year and far faster than spending as a whole.

## The Topline: Up Every Year

![Software maintenance services, 133 departments combined, FY19-FY25](images/theme_software_maintenance_total.png)

The 133 departments with files for every year recorded $180.9 million in FY19, $235.2 million in FY20, $304.9 million in FY21, $319.6 million in FY22, $410.1 million in FY23, $425.7 million in FY24 and $440.2 million in FY25. FY25 was about 2.43 times FY19. Total spending by the same departments rose about 51% over those years.

Put another way, for every $1,000 these departments spent in FY19, about 57 cents went to software maintenance. In FY25 it was about 93 cents.

## Who Leads

![Software maintenance services: top departments, FY25](images/theme_software_maintenance_top.png)

Across all 169 units with FY25 data, the line came to $504.9 million. The Employment Development Department recorded $100.9 million, about 20.0% of that. The California Department of Technology recorded $59.4 million; it has no FY19 file, so it is in the ranking but not in the combined chart, and its own ledger only gained account detail in FY24 ([[the-state-rents-its-software-now|The State Rents Its Software Now]]). CAL FIRE followed at $40.3 million, the Highway Patrol at $31.5 million and State Hospitals at $26.5 million.

The top five held about 51.2% of the FY25 total and the top ten about 68.6%. Ninety-six units recorded some software maintenance in FY25, 43 recorded at least $1 million, and 12 recorded at least $10 million.

## One Department's Share, and Everyone Else's

The Employment Development Department's line went from $18.3 million in FY19 to $33.9 million in FY20, $54.3 million in FY21, $95.0 million in FY23 and a peak of $110.4 million in FY24, before $100.9 million in FY25. That is about 5.5 times the FY19 figure. Its share of the combined total rose from about 10.1% in FY19 to about 25.9% in FY24 and 22.9% in FY25.

The growth was not only there. Set the Employment Development Department aside and the other departments in the combined total still went from $162.5 million to $339.3 million, about 109% more. CAL FIRE went from $7.2 million to $40.3 million, about 5.6 times, with the largest single step, $17.2 million, between FY24 and FY25. Health Care Services went from $1.4 million to $23.9 million, about 17 times. State Hospitals went from $10.3 million to $26.5 million and the Highway Patrol from $15.7 million to $31.5 million.

Not every department grew. Of the 133, 65 recorded more in FY25 than in FY19 and 46 recorded less. Child Support Services fell from $14.5 million in FY20 to $0.8 million in FY25, while its "Info Tech Service-Subscription" line went from $0.1 million in FY23 to $8.3 million in FY25, which looks like the same kind of cost under a newer label ([[the-subscription-line|The Subscription Line]]). The Franchise Tax Board fell from $14.3 million to $9.6 million.

## The Tension: A Rising Floor

The critical read is that maintenance is the cost of software the state already owns, and it compounds. A line that grew about 2.4 times while total spending grew by half means each new system adds a support bill that does not go away when the project ends. A department that depends on one vendor's support has limited room when the contract comes up.

The generous read is that this is what a government that runs more of its services online should look like on a ledger. Paying to support a working system is usually cheaper than replacing it, and steady maintenance can be a sign of systems being kept current rather than left to fail. Some of the growth may also be bookkeeping, with costs moving into this account from others, and a few departments show the reverse movement as subscriptions take over.

## What the Data Doesn't Show

These are unaudited accounting totals, and they do not name vendors, systems or contracts. The combined chart adds only the 133 departments with files for every year from FY19 through FY25; the ranking chart covers all 169 units with FY25 data, which is why the Department of Technology appears in one and not the other. The repo's saved aggregates keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small software lines in large departments can be missed and the totals are best read as lower bounds. Account labels are truncated and can be recoded between years. Some units, including the CSU campuses, the UC entry and the Lottery, record nearly everything through one interface account and show almost nothing here. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files, so their software costs are absent.

Software maintenance is one of the clearest places where past decisions set future budgets: each system the state builds or buys leaves behind a bill that the ledger records long after anyone remembers the launch. How much of the state's technical capacity sits in those support contracts, rather than in its own staff, is a question these files raise without answering.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/software-maintenance.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-seventeenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
