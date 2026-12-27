---
title: "California Counts: Where the Interest Sits"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - debt
---

# Where the Interest Sits

## Spending filed as debt service nearly tripled from FY19 to FY25 but stays a sliver of the books, and one interest line filed elsewhere was larger than all of it in FY25

Debt service is the cost of borrowing: the interest and principal a borrower pays back on bonds and loans. In Open FI$Cal, departments that carry their own debt record those payments under an account category called "Debt Service." Read across departments, the category is small, concentrated in a few borrowers, and far from a complete picture of what the state pays to borrow.

## The Topline: Small and Rising

![Debt service, 133 departments combined, FY19-FY25](images/theme_debt_service_total.png)

The 133 departments with files for every year recorded $219.0 million in debt service in FY19, $274.2 million in FY20, $336.4 million in FY21, $366.2 million in FY22, $377.2 million in FY23, $391.6 million in FY24 and $617.8 million in FY25. FY25 was about 2.82 times FY19, and the single-year increase from FY24 to FY25 was $226.2 million.

That is still very little against the books as a whole: about 0.07% of these departments' net spending in FY19 and about 0.13% in FY25.

## Three Borrowers

![Debt service: top departments, FY25](images/theme_debt_service_top.png)

Across all 169 units with FY25 data, 14 recorded any debt service, and 10 recorded $1 million or more, for $620.8 million in total. The State Water Resources Control Board alone was about 55.8% of it, and the top three about 88.5%.

The Water Board recorded $142.6 million in FY19 and $346.3 million in FY25. Two lines make up the total: "Debt Service - Interest - Rev," which went from $62.4 million to $84.3 million, and "Debt Service - Principal - Rev," which went from $80.2 million to $103.0 million in FY24 and then $261.9 million in FY25. The FY25 jump in principal accounts for most of the year's rise in the combined figure. Debt service was about 12.4% of the board's FY25 spending. An earlier installment, [[the-water-board-is-also-a-bank|The Water Board Is Also a Bank]], read the board as a lender to local water systems; my understanding is that the "Rev" lines are revenue bonds tied to that lending.

The Health Facilities Financing Authority recorded nothing in this category through FY20, then $120.2 million in FY21 and $139.2 million in each of the last three years, split between principal ($84.2 million in FY25) and interest ($55.0 million). [[the-hospital-authoritys-housing-debt|The Hospital Authority's Housing Debt]] read that ledger in detail. The Judicial Branch appears only in FY25, with $64.1 million under "Debt Service - Other."

The rest are small and mostly steady. Veterans Affairs recorded between $25.2 million and $26.3 million every year. The Board of State and Community Corrections rose from $8.4 million to $23.9 million, most of it in "Debt Service - Other - LRB," a label my understanding is refers to lease revenue bonds. Public Health recorded $14.5 million in each year from FY19 to FY24 and $3.1 million in FY25.

## The Interest Filed Elsewhere

The category does not capture every payment that looks like debt. The Employment Development Department's "Interest Expense - Loans" recorded $29.3 million in FY21, $333.5 million in FY22, $301.6 million in FY23, $467.3 million in FY24 and $628.4 million in FY25. EDD's Debt Service category holds nothing but four entries in FY22 that net to zero, so none of this interest is in the theme. In FY25 that one line was larger than the whole combined category. [[the-interest-on-the-pandemic|The Interest on the Pandemic]] linked it, as a reading rather than a fact in the file, to the state's federal borrowing for pandemic unemployment benefits.

Veterans Affairs shows the same split inside one department. Its debt service category holds only "Debt Service - Other," $25.4 million in FY25. Two other lines, "Debt Service - Interest - GO" and "Debt Service - Principal - GO," together recorded $76.8 million in FY21 and $69.0 million in FY25, and they sit outside the category. Their labels say debt service; their classification does not.

## The Tension: A Thin Line or a Hidden One?

The critical read is that a reader looking for the cost of the state's borrowing in its department books will find a category that misses the largest interest bill in these files, and that splits a single department's bond payments across classifications. If the category cannot be trusted to hold what its labels describe, the public cannot easily answer how much borrowing costs.

The generous read is that most of the state's general obligation debt is, as I understand it, paid outside these department ledgers, so a small category is expected. What is left here belongs to a handful of units that run their own loan programs and pay for them from their own revenues, and the steady, scheduled amounts at Veterans Affairs, Developmental Services and the Conservation Corps look like ordinary bond repayment.

## What the Data Doesn't Show

The combined chart adds up only the 133 departments with files for every year shown; the ranking chart covers all 169 units with FY25 data. The repo's saved totals keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small debt payments in large departments can be missed and these totals are best read as lower bounds. This measure counts only the "Debt Service" category, so interest and principal filed under other categories, like EDD's and part of Veterans Affairs', are left out. Account labels are truncated and can be recoded between years. The CSU campuses, the UC entry and the Lottery record nearly everything in one interface account and show nothing here. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files. The data shows payments, not the debt outstanding or its interest rate.

Borrowing is one of the few ways a state commits future budgets today, and the clearest record of that commitment should be easy to find. In these files it is scattered across categories, which leaves the question of what California owes, and to whom, for other sources to answer.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/debt-service.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-thirty-fourth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
