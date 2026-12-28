---
title: "California Counts: The Charges That Cancel"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - overhead
---

# The Charges That Cancel

## Departments recorded about 36% more in central overhead charges in FY25 than in FY19, and nearly all of it was matched by negative entries in the same books

A large department has offices that serve the rest of it, such as accounting, personnel and information technology. My understanding is that many departments spread the cost of those offices across their programs by charging each program a share and recording a matching credit where the cost began. In Open FI$Cal the charges sit in an account category called "Departmental Services" and the credits in one called "Internal Cost Recovery." Read across departments, the charges grew steadily, and the credits grew with them.

## The Topline: Steady Growth

![Departmental services charges (central overhead), 133 departments combined, FY19-FY25](images/theme_overhead_charges_total.png)

The 133 departments with files for every year recorded $1,627.7 million in departmental services charges in FY19, $1,719.8 million in FY20, $1,781.9 million in FY21, $1,901.6 million in FY22, $2,000.4 million in FY23, $2,054.6 million in FY24 and $2,210.6 million in FY25. FY25 was about 1.36 times FY19, and the figure rose every year. As a share of these departments' net spending it stayed near half a percent: about 0.52% in FY19 and about 0.47% in FY25.

## Where the Charges Are Largest

![Departmental services charges (central overhead): top departments, FY25](images/theme_overhead_charges_top.png)

Across all 169 units with FY25 data, $2,211.8 million was recorded and 32 units recorded $1 million or more. The Department of Public Health led with $398.8 million, followed by the Highway Patrol at $293.8 million, Health Care Services at $272.1 million, Industrial Relations at $239.0 million and Consumer Affairs at $137.7 million. Those five were about 60.6% of the total.

Growth among the leaders varied. Industrial Relations went from $140.0 million in FY19 to $239.0 million, about 1.71 times. Public Health grew about 1.51 times, the Highway Patrol about 1.42 times and Health Care Services about 1.39 times. Consumer Affairs was essentially flat, at $136.2 million in FY19 and $137.7 million in FY25.

Relative to their own size, the charges matter most in smaller regulators. They were about 36.5% of the Department of Financial Protection and Innovation's FY25 spending, about 19.8% of Consumer Affairs', about 18.7% of the State Controller's and about 13.9% of Industrial Relations'.

## The Mirror Line

The pattern that matters most is in the credits. The same 133 departments recorded negative $1,699.6 million in "Internal Cost Recovery" in FY19 and negative $2,163.8 million in FY25. Add the two categories and the net was negative $71.9 million in FY19, $3.3 million in FY20, $56.4 million in FY21, $18.8 million in FY22, $9.2 million in FY23, negative $30.3 million in FY24 and $46.7 million in FY25. In each year the net was a small fraction of the gross charges.

Department by department, the match is often exact. Of the 32 units with charges of $1 million or more in FY25, 21 recorded credits within 2% of their charges. The Highway Patrol's $293.8 million in charges, almost all in an account labeled "Indirect Distributed Cost," sat against negative $292.7 million in cost recovery. Industrial Relations recorded $239.0 million against negative $237.7 million, and Veterans Affairs $71.8 million against negative $71.8 million. An earlier installment, [[the-renamed-regulator|The Renamed Regulator]], found the same pair at Financial Protection and Innovation.

Some departments do not balance. Health Care Services recorded $272.1 million in charges and negative $185.3 million in credits, and Public Health $398.8 million against negative $455.1 million. The Governor's Office of Business and Economic Development recorded $13.5 million in FY25 and the Department of Aging $10.7 million with no recovery line at all; my understanding is that charges like these can come from another unit, such as an agency secretary's office, rather than from the department's own central offices.

A few departments stopped using the pair. The Air Resources Board recorded $53.9 million in FY19 and $56.5 million in FY20, then $1.4 million in FY21 and $0.3 million a year after that, and its credits vanished with them. Toxic Substances Control recorded $44.2 million in FY19 and nothing in FY25, after a negative $54.8 million entry in FY24 ([[the-three-million-entries|The Three Million Entries]]).

## The Tension: Real Costs, Netted Away

The critical read is that the cost of running a department's central offices is real, it grew by more than a third in six years, and the ledger's way of recording it makes it disappear from the totals. A reader who looks only at net spending cannot see that overhead rose, and a reader who looks only at the charges sees an expense that was, in accounting terms, already counted elsewhere.

The generous read is that this is careful cost accounting. Allocating overhead to programs lets each program show its full cost, which can matter for federal grants and for regulators whose fees are meant to cover the cost of their programs. The matching credit keeps the department's total honest, and the steady growth roughly tracks the growth in payroll across these books.

## What the Data Doesn't Show

The combined chart adds up only the 133 departments with files for every year shown; the ranking chart covers all 169 units with FY25 data. The repo's saved totals keep each department's 60 largest values per year in each column and fold the rest into "(other)," so small charges in large departments can be missed and these totals are best read as lower bounds; for the same reason, a department's credits may sit partly in "(other)." Account labels are truncated and can be recoded between years. The CSU campuses, the UC entry and the Lottery record nearly everything in one interface account and show nothing here. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files. The data does not show which offices the charges paid for or how each department sets its rates.

Every organization has to decide how to account for the people who keep it running, and California's departments mostly do it by moving the cost around inside their own books. That keeps the totals clean and makes the cost of administration, one of the few direct measures of state capacity, harder to see than almost anything else in the ledger.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/overhead-charges.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-thirty-fifth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
