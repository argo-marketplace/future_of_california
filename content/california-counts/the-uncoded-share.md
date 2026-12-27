---
title: "California Counts: The Uncoded Share"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - transparency
---

# The Uncoded Share

## The share of spending with no program code nearly halved from FY19 to FY25, but almost all of the drop is the Employment Development Department getting smaller; everywhere else, the blank share stayed near a tenth

Each spending row in Open FI$Cal has a field for the program it served, such as a licensing program or a grant program, and departments can leave it empty. A blank program code does not mean the money is unaccounted for, but it does mean a reader of the public files cannot tell what the spending was for beyond its account and fund. The series overview reported the combined blank share for FY19 and FY25. This installment asks who leaves the field empty, and finds that one large ledger explains most of the change.

## The Topline: A Pandemic Peak, Then a Decline

![Spending with no program code, 133 departments combined, FY19-FY25](images/theme_blank_program_codes_total.png)

Across the 133 units with files for every year, spending with no program code was 25.2% of the total in FY19 and 34.5% in FY20, the peak. It fell to 22.7% in FY21 and 20.2% in FY22, then to between 13.9% and 14.8% from FY23 through FY25. In dollars, uncoded spending was $79.3 billion in FY19, $162.5 billion in FY20 and $65.9 billion in FY25.

## One Ledger Moves the Line

The Employment Development Department leaves the field blank on nearly everything: between 97.8% and 99.7% of its spending in every year. Because its ledger swelled and then shrank, it set the combined share.

| | FY19 | FY20 | FY22 | FY25 |
|---|---|---|---|---|
| EDD uncoded spending | $52.9B | $129.0B | $23.6B | $26.8B |
| EDD share of all uncoded spending | 66.7% | 79.4% | 31.3% | 40.6% |
| Uncoded share, other 132 units | 10.1% | 9.8% | 14.8% | 8.7% |

Without EDD, the blank share of the other 132 units was 10.1% in FY19, rose to 14.0% in FY21 and 14.8% in FY22, and fell back to 8.7% in FY25. Their uncoded dollars went from $26.4 billion to $51.7 billion in FY22 and $39.2 billion in FY25. The combined decline from about a quarter to about a seventh is mostly a change in EDD's size, not a change in how departments code their books. [[the-interest-on-the-pandemic|The Interest on the Pandemic]] read the department's ledger.

## Who Leaves It Blank

![Share of spending with no program code: highest, FY25](images/theme_blank_program_codes_top.png)

The ranking chart covers the 108 units that spent at least $50 million in FY25, and every unit shown recorded about 100% or more with no program code. Shares above 100%, such as the School Finance Authority's 103.9% and High-Speed Rail's 101.6%, mean that the coded lines summed to a negative amount. Among the 108, 29 left the field blank on at least 99.5% of their spending, 16 coded all but less than 0.5% of it, and 62 fell in between. The Franchise Tax Board came out at negative 76.0%, because its uncoded lines were net negative.

The habit is durable. Forty-eight of the 133 units left at least 99.5% of their spending uncoded in every year from FY19 through FY25, among them the Governor's Office of Emergency Services, CalRecycle, the Student Aid Commission, the Health Benefit Exchange and all six agency secretaries' offices in the data. Across all 169 units, the 73 that left at least 99.5% uncoded in FY25 spent $23.2 billion between them. The Office of Data and Innovation, whose ledger leaves even the account field empty, is the extreme case ([[the-blank-ledger|The Blank Ledger]]).

The largest departments are among the best coded. Health Care Services left 0.6% of its FY25 spending uncoded, Social Services 1.6% and Education almost none. By dollars, the largest uncoded amounts in FY25 after EDD were the University of California entry at $5.4 billion, Emergency Services at $4.5 billion and Housing and Community Development at $4.4 billion. Housing and Community Development's blank share rose from 64.9% in FY19 to 91.8% in FY25, and the Wildlife Conservation Board's from 36.9% to 81.8%. The Military Department went from 19.4% to 0.5%.

## The Tension: Missing Detail or Unneeded Field?

The critical read is that tens of billions of dollars a year reach the public files with no statement of the program they served, and that the improvement in the combined figure is an artifact of one department's shrinking ledger. Departments that never fill the field have had seven years to start.

The generous read is that a program code adds little for a unit that runs only one program. A commission, a conservancy or an agency secretary's office may have nothing to distinguish, and their account and fund fields already say what was bought and with what money. The departments that run many programs, such as Health Care Services, Social Services and Education, code nearly everything.

## What the Data Doesn't Show

The combined chart sums the 133 units with files for every year from FY19 through FY25; the ranking chart draws on all 169 units with FY25 data, limited by size. The repo's aggregates keep each department's 60 largest program labels per year and fold the rest into "(other)"; a blank is counted only when it is among those values, so totals for small units are reliable and the measure could miss a small blank amount in a large department. Program labels are truncated and can be recoded between years. Shares are taken against net totals, which is why some exceed 100% or fall below zero. Units that put nearly everything in one interface account can still fill the program field or skip it: the UC entry left 98.9% of FY25 uncoded, while the Lottery recorded no uncoded spending at all. The files do not show whether a department tracks programs in another system. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files.

A field left blank costs nothing to the department and something to every outside reader. Whether a statewide system should require it is a question about what the state wants its books to explain, and the ledgers show that so far the answer has been left to each department.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/blank-program-codes.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-forty-fourth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
