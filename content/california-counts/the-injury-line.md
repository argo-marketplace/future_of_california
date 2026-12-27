---
title: "California Counts: The Injury Line"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - line-items
  - workers-compensation
---

# The Injury Line

## Workers' compensation rose 40% across state departments, and two-thirds of the increase belongs to a department that mostly runs its programs from offices

Workers' compensation is the closest thing a ledger has to a record of people getting hurt. Across 132 state departments the account went from $313.1 million in FY19 to $437.2 million in FY25. The largest sums sit where a reader would expect, with patrol officers, firefighters and hospital staff. The largest increase sits somewhere else.

## The Topline: A Step in FY22

![Workers' compensation, FY19-FY25](images/line_workers_comp_total.png)

The account recorded $313.1 million in FY19, $305.6 million in FY20, $324.2 million in FY21, $409.4 million in FY22, $392.5 million in FY23, $424.0 million in FY24 and $437.2 million in FY25. Three departments with physically risky work recorded $253.9 million of the FY25 total between them. The Highway Patrol recorded $103.9 million, CAL FIRE $80.1 million and State Hospitals $69.9 million.

The step up in FY22 comes mostly from the Department of Social Services, which went from $7.2 million in FY21 to $60.4 million in FY22 and $89.2 million in FY25. That one department accounts for about 66% of all the growth since FY19.

## A Rate That Makes No Sense

![Workers' compensation per $100 of salaries, FY19-FY25](images/line_workers_comp_per_100_salary.png)

Measured against salaries, the Social Services figure cannot be about its own office staff. It works out to about $15.7 per $100 of salaries in FY25, compared with $5.9 at the Highway Patrol and $4.6 at CAL FIRE. Paperwork is not nearly three times as dangerous as freeway patrol.

My reading is that the account now carries coverage for In-Home Supportive Services, the program that pays caregivers to look after older and disabled Californians at home. The department oversees that program, and its caregivers are not on the department's payroll. The data does not confirm this, and an earlier installment, [[the-caregivers-department|The Caregivers Department]], found other accounts in the same ledger whose labels do not match what they appear to hold. If the reading is right, the FY22 step is a change in where a cost is recorded, not a wave of injuries.

## Everyone Else

Without Social Services, the line went from $306.2 million to $348.0 million, about 14% more, while salaries at the same departments grew about 38%. Relative to pay, the cost of injuries across most of state government fell.

Part of that decline is also bookkeeping. The Judicial Branch recorded $14.2 million in FY19 and $12.0 million in FY22, and then the account disappears from its largest lines in FY23. Courts did not stop having injuries that year.

## The Tension: Safer Work or Quieter Books?

The critical read is that a number this useful should be easier to trust. A department with one of the state's largest workers' compensation bills has no explanation for it in the public file, and another's bill vanished without a note. Someone using this data to ask whether state jobs are getting safer would be misled twice.

The generous read is that the underlying trend looks encouraging. At the Highway Patrol, CAL FIRE and State Hospitals, the cost per $100 of salaries was at or slightly below its FY19 level in FY25, through a pandemic and several severe fire seasons.

## What the Data Doesn't Show

This data shows payments, not injuries. A claim can be paid for decades after someone is hurt, so a given year's cost reflects many earlier years. It does not show the number of claims, their causes or how long people were off work. The departments of Corrections and Rehabilitation, Transportation, Motor Vehicles and Water Resources do not publish department spending files on the portal, so they are missing from every figure here. The saved totals keep each department's 60 largest accounts, so up to $1.2 million could be missing in any one year.

Behind this line are people who fell, burned a hand or were struck at work. The ledger converts them to dollars and then, in at least two places, seems to lose track of whose dollars they were.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Figures cover the 132 departments with files for every year from FY19 through FY25, leaving out the Department of Rehabilitation, whose FY19 is only partly recorded. Files retrieved December 12, 25 and 26, 2026; the [department aggregates with checksums](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments) let anyone re-download and check a figure, and `scripts/open_fiscal/lines.py` reproduces the totals and charts. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-ninth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
