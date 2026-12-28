---
title: "California Counts: The Injury Bill"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - workers-compensation
---

# The Injury Bill

## Workers' compensation charges rose about 41% from FY19 to FY25, and nearly two-thirds of the increase came from one department whose line grew about thirteenfold

When a state employee is hurt on the job, the cost of medical care and lost wages is charged back to the department that employs them. In Open FI$Cal that cost appears as an account labeled "Workers' Compensation," and reading it across departments gives a rough map of where state work is physically risky. Most of the map is steady and follows payroll. One department breaks it.

## The Topline: Up 41%, Mostly in One Year

![Workers' compensation charges, 133 departments combined, FY19-FY25](images/theme_workers_comp_total.png)

The 133 departments with files for every year recorded $313.1 million in FY19, $305.6 million in FY20, $324.2 million in FY21, $409.4 million in FY22, $392.5 million in FY23, $427.1 million in FY24 and $440.3 million in FY25. That is about 41% more over six years, an increase of $127.2 million.

Most of that came in a single year. Between FY21 and FY22 the combined line rose by $85.2 million, and $53.2 million of it was the Department of Social Services.

For scale, the same 133 departments recorded salaries and wages of $10,856.0 million in FY19 and $15,143.5 million in FY25, about 39% more. Workers' compensation was about $2.88 per $100 of salaries in FY19 and about $2.91 in FY25. Across the whole state, in other words, the injury bill grew roughly in step with payroll.

## The Departments That Lead

![Workers' compensation charges: top departments, FY25](images/theme_workers_comp_top.png)

Four departments stand well apart from the rest. In FY25 the California Highway Patrol recorded $103.9 million, Social Services $89.2 million, CAL FIRE $80.1 million and the Department of State Hospitals $69.9 million. Together that is $343.1 million, about 78% of the $441.0 million recorded by all 169 units with FY25 data. The fifth, the Employment Development Department, recorded $14.5 million. Of all 169 units, 116 recorded any charge at all and 22 recorded more than $1 million.

Three of the four leaders look like what the account is meant to measure. The Highway Patrol's charge was about $5.87 per $100 of its own salaries and wages in FY25, CAL FIRE's about $4.59 and State Hospitals' about $4.70, all above the statewide figure and each within about half a dollar of its FY19 level. Officers on highways, firefighters and staff in secured psychiatric hospitals do work where injuries are more likely.

## The Department That Doesn't Fit

Social Services recorded $6.8 million in FY19, $6.1 million in FY20 and $7.2 million in FY21. Then it recorded $60.4 million in FY22, $68.8 million in FY23, $80.3 million in FY24 and $89.2 million in FY25, about 13 times its FY19 level. Of the combined $127.2 million increase since FY19, $82.4 million, about 65%, was this one department. Set it aside and the other 132 rose from $306.2 million to $351.1 million, about 15%.

The size is the clue. Social Services' FY25 charge was about $15.67 per $100 of its own salaries and wages, which were $569.4 million. No other large employer comes close. A charge that large relative to the department's staff suggests it covers people who are not on the department's payroll. My understanding, from outside this data, is that the state carries workers' compensation for caregivers in In-Home Supportive Services, the program at the center of [[the-caregivers-department|The Caregivers' Department]]. The file does not say so, and the timing could reflect other changes in the department in FY22.

A few lines moved the other way. The Department of Developmental Services recorded $26.6 million in FY24 and $7.6 million in FY25. The Judicial Branch recorded $14.2 million in FY19 and $12.0 million in FY22, and the account then disappears from its file, which looks like a change in how the charge is booked rather than an end to injuries.

## The Tension: Risk or Bookkeeping?

The critical read is that an unavoidable cost is rising and is concentrated where the state asks people to do dangerous work. The largest increase sits in a department whose own payroll cannot explain it, so the books carry an injury cost for a workforce they do not otherwise show.

The generous read is that the statewide rate barely moved. Per $100 of salaries, the 133 departments paid about the same in FY25 as in FY19, so the charge for each payroll dollar barely changed. If the Social Services line does cover caregivers in a large and growing program, it is a cost that comes with deciding to pay for home care, and recording it in one place is more transparent than spreading it across counties.

## What the Data Doesn't Show

The ledger shows charges, not injuries: it does not count claims, days lost, or the kind of harm. It does not say who the injured workers were, so the Social Services reading rests on scale and outside context. The combined chart adds only the 133 departments with files in every year from FY19 through FY25; the ranking covers all 169 units with FY25 data. The repo's saved totals keep each department's 60 largest accounts per year and fold the rest into "(other)," so a small department's charge can be missed, and these figures are best read as floors. Labels are truncated and can be recoded between years, as the Judicial Branch line suggests. The CSU campuses, the UC entry and the Lottery record almost everything in one interface account and show nothing here, and Caltrans, Corrections, Motor Vehicles and Water Resources, which employ many people in physical work, are not in Open FI$Cal's department files at all.

A state's injury bill is one of the few places where its books record the physical cost of its work. That the biggest new piece of it may belong to people the state pays for but does not employ says something about how far the state's workforce now reaches past its own payroll.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/workers-comp.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-ninth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
