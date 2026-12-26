---
title: "California Counts: The Bond Relay"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-6350
  - school-construction
---

# The Bond Relay

## School facilities aid swung between $962.5 million and $2.4 billion a year as one bond fund ran down, the General Fund carried the program for three years, and a second bond fund took over in FY25

The School Facilities Aid Program is how the state pays its share of building and modernizing K-12 school buildings: it sends money to school districts for approved projects. An earlier installment, [[school-facilities-crumbling-classroom|The Crumbling Classroom]], looked at the condition of those buildings. This one reads the program's ledger in Open FI$Cal, which records $11,522.9 million from FY19 through FY25. Almost all of it is grants to local governments, so the interesting question is not what it buys but who paid for it in each year, and the answer changed twice.

## The Topline: A Peak and a Trough

![School Facilities Aid Program total spending, FY19-FY25](images/school_facilities_aid_total_spending.png)

The program recorded $1,551.7 million in FY19, $1,446.4 million in FY20, $1,632.3 million in FY21, $2,444.6 million in FY22, $2,063.4 million in FY23, $962.5 million in FY24 and $1,422.0 million in FY25. The FY22 peak was about 2.5 times the FY24 trough, and FY25 was about 8% below FY19.

Within each year the money is lumpy. The last accounting period of the year often carries the most: $944.8 million in FY19, about 61% of that year, and $919.7 million in FY23. The first period is negative every year, as low as negative $670.6 million in FY24 and negative $647.8 million in FY20. My reading is that these are year-end entries reversed when the next year opens, which would make the first period an accounting artifact rather than money coming back, though the file does not label them.

## What It Buys

![School Facilities Aid Program spending by category, FY19-FY25](images/school_facilities_aid_category_mix.png)

"Grants and Subventions - Gov" was about 97% or more of net spending in every year. The rest is mostly an account labeled "SCO Inbound Interface Dept Exp," which recorded $160.5 million over the seven years, with a high of $59.5 million in FY22. A small negative line under facilities operations, tied to a fund labeled "Charter School Facilities Acco," appears every year and is an accounting entry. The file shows no payroll; outside this data, my understanding is that the program is administered by staff budgeted in another department.

Bond-funded spending is coded to opaque program categories. Two dominate. "Unsched Items of Approp Cat 11" was $909.2 million in FY19, near zero in FY23 and FY24, and $490.4 million in FY25. "Unsched Items of Approp Cat 13" was $704.7 million in FY21, near zero in FY24 and $838.4 million in FY25. Outside this data, my understanding is that the program pays separately for new construction and for modernization, but I could not confirm which category is which. General Fund spending carries no program code at all.

## Who Pays: The Relay

| Fiscal year | "2016 State School Facilities" | General Fund | "2024 State School Facilities" |
|---|---|---|---|
| FY19 | $1,452.6 million | $0.0 million | $0.0 million |
| FY20 | $1,476.3 million | $0.0 million | $0.0 million |
| FY21 | $1,356.4 million | $740.0 million | $0.0 million |
| FY22 | $950.4 million | $1,333.7 million | $0.0 million |
| FY23 | $412.3 million | $1,225.0 million | $0.0 million |
| FY24 | $34.5 million | $932.6 million | $0.0 million |
| FY25 | $13.8 million | $56.0 million | $1,327.5 million |

The fund labeled "2016 State School Facilities" paid about 94% of spending in FY19 and $5,696.4 million over the seven years, then tapered to almost nothing. The General Fund, which paid nothing in FY19 or FY20, paid $4,287.3 million from FY21 through FY25, about 97% of FY24's spending. In FY25 the fund labeled "2024 State School Facilities," empty until then, paid about 93%. By their names these are state school bond funds, though I did not confirm the measures behind them. Four older bond funds, with 1998, 2002, 2004 and 2006 in their labels, together net between negative $28.8 million (FY20) and $64.6 million (FY23) a year.

FY21 contains large offsetting entries. The General Fund's $740.0 million arrived in the same year as a negative $736.7 million budget line labeled "Non-BA Exp Trsf Less by FD 695" and a negative $487.1 million in a fund labeled "CA Pre-K Full-Day Kindergarten." That fund then recorded $123.8 million in FY22 and $361.9 million in FY23, and nets to $22.3 million over FY19 to FY25. These look like transfers between funds rather than money returned by districts, but I could not confirm what they were.

## The Tension: Bridge or Substitute?

The critical read is that a program paid almost entirely from bond funds in FY19 and FY20 then leaned on the General Fund, which paid most of it for three years and $4,287.3 million over FY21 to FY25, money that competed with every other ongoing state cost. A program whose annual total can fall by more than half from one year to the next gives districts little basis for planning, and the new bond fund's first year looks like a catch-up rather than a steady pace.

The generous read is that the General Fund kept projects moving when one bond was nearly spent and the next had not arrived, which may have avoided a stall in construction while districts waited. Paying cash instead of borrowing also avoids interest. And the switch back to bond funding in FY25 shows the bridge was temporary.

## What the Data Doesn't Show

This is unaudited, accounting-level data that records inputs, not outcomes. It does not name the districts that received money, the projects funded, or how long districts waited. It does not explain the program categories or the FY21 offsetting entries. It shows spending, not bond sales, so it cannot show how much bond authority remains. Large first-period reversals make the timing within a year hard to read. FY25 figures may still change as year-end entries post.

The ledger shows that the state's main school construction program depends on which pot of money happens to be full. Whether school buildings, which last decades, should be paid for by money that arrives in bursts is a question about state capacity that runs well beyond this one file.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 6350, School Facilities Aid Program, FY19 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/school-facilities-aid/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-seventy-first installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
