---
title: "California Counts: Where the Rows Are"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - transparency
---

# Where the Rows Are

## Social Services posted 12.4 million spending rows in FY25, about 25 times as many as Health Care Services, which spent nearly three times as much

Every line in an Open FI$Cal spending file is one transaction row: a payment, a correction, a transfer or a piece of a larger entry. The number of rows says nothing directly about how much a department spent, but it says a lot about how its money moves, in many small pieces or a few large ones. This installment counts the rows in each department's yearly file. The count grew far more slowly than spending did, and it sits in very few places.

## The Topline: Rows Grew 7%, Dollars 51%

![Spending transactions recorded, 133 departments combined, FY19-FY25](images/theme_transactions_total.png)

The 133 units with files for every year posted 42.2 million rows in FY19, 38.0 million in FY20 and 53.3 million in FY21, the high point. The count then eased to 50.6 million, 45.6 million, 48.3 million and 45.2 million in FY25. FY25 was about 7.2% above FY19, while the same units' net spending rose about 50.8%. The average row grew from about $7,500 to about $10,500.

The FY21 jump came from two ledgers. From FY20 to FY21 the combined count rose by 15.3 million rows, and the Department of Insurance added 8.8 million of them and the Franchise Tax Board 5.0 million. Insurance went on to 15.4 million rows in FY22, the subject of [[the-regulator-in-fifteen-million-rows|The Regulator in Fifteen Million Rows]], before falling to 3.9 million in FY25.

## Who Posts the Most

![Spending transactions recorded: top departments, FY25](images/theme_transactions_top.png)

The ranking chart covers all 169 units with FY25 data, which together posted about 45.8 million rows. The Department of Social Services posted 12,406,965 of them, about 27.1%. With State Parks at 4,486,966, Insurance at 3,887,727, the Franchise Tax Board at 3,829,869 and Toxic Substances Control at 3,395,685, the top five held about 61.2% of all rows, and the top ten about 80.0%.

At the other end, the median unit posted 6,785 rows in FY25, and 95 of the 169 posted fewer than 10,000. Only ten passed a million.

Social Services has been the largest every year in this window except FY21 and FY22, when Insurance passed it. Its count was 15.3 million in FY19, 9.4 million in FY20 and 14.1 million in FY24, and its average row rose from about $2,300 to about $5,500.

## Rows and Dollars Point in Different Directions

The ledgers that move the most money post comparatively few rows. Health Care Services recorded $192.3 billion in FY25 across 504,162 rows, about $381,000 a row. Education recorded $83.3 billion in 487,709 rows, about $171,000 a row. The Community Colleges Chancellor's Office recorded $9.4 billion in 9,004 rows, about $1.0 million each, and the University of California entry recorded $5.5 billion in 724 rows, about $7.6 million each.

The ledgers that post the most rows tend to move money in small pieces. State Parks averaged about $271 a row in FY25, Toxic Substances Control about $127 and Insurance about $161. Social Services, at about $5,500, falls between. My understanding is that a department paying many individual providers or processing many small charges will post many rows, while one that sends large transfers to other governments will post few; the files show the counts, not the reason.

Some ledgers changed shape quickly. State Parks went from 1,373,952 rows in FY19 to 2,034,230 in FY24 and 4,486,966 in FY25, about 3.27 times the FY19 count, while its spending rose from $666.8 million to $1.2 billion. Toxic Substances Control went from 1.2 million rows to 3.4 million ([[the-three-million-entries|The Three Million Entries]]). The Department of Technology posted 4,358 rows in FY23 and 381,055 in FY24.

## The Tension: Detail or Noise?

The critical read is that row counts measure how much a reader would have to sift, not how much is revealed. The Employment Development Department posted 3.1 million rows in FY25 and still left the program field blank on 98.2% of its spending ([[the-uncoded-share|The Uncoded Share]]), and a ledger of 724 rows can carry billions in a handful of transfers. Sudden jumps of millions of rows in a single department suggest changes in how entries are recorded, which makes year-to-year comparisons harder.

The generous read is that a large row count usually means the state is recording real activity at a fine grain: individual payments, purchases and corrections that a reader can, in principle, inspect. The fact that the files can be counted at all, across 169 units and seven years, is a measure of how much the state publishes.

## What the Data Doesn't Show

The combined chart sums only the 133 units that have a file for every year from FY19 through FY25, while the ranking chart covers all 169 units with FY25 data. Unlike the series' dollar themes, this count comes from each yearly file's own row total, so it is not affected by the repo's practice of keeping the 60 largest values per column. A row is not a payment: one purchase can span several rows, and reversals and corrections each add rows. The CSU campuses, the UC entry and the Lottery record nearly everything in one interface account, which may also keep their counts low. Account labels, which are truncated and can be recoded between years, play no part in a row count. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files, so their rows are missing.

How finely a state records its spending is itself a design choice, and it shapes what an outside reader can learn. The count shows where the detail is kept; whether anyone inside or outside government uses it is something the rows cannot say.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/transactions.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-forty-second installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
