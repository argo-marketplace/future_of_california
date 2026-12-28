---
title: "California Counts: In Lockstep"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - pensions
---

# In Lockstep

## Pension contributions cost about 30 cents per salary dollar in FY25, and in FY24 the ratio fell in 113 of 114 departments at once before rising again in 112

Each state department pays into the retirement system for the people on its payroll, and in Open FI$Cal those payments go to an account labeled "Retirement - General." My understanding, from outside this data, is that the rate is set as a percentage of pay by the pension system's actuaries rather than by the department. Dividing the line by "Salaries & Wages" shows what that looks like from inside the ledgers: a cost that varies little from one department to the next and moves, when it moves, all at once.

## The Topline: Up, With Two Synchronized Dips

![Retirement contributions per salary dollar, 133 departments combined, FY19-FY25](images/theme_retirement_contributions_total.png)

Across the 133 departments with files for every year from FY19 through FY25, combined contributions per salary dollar were about 28.7 cents in FY19, 24.7 cents in FY20, 25.7 cents in FY21, 29.1 cents in FY22, 30.2 cents in FY23, 24.5 cents in FY24 and 29.6 cents in FY25. In dollars, the line went from $3,117.8 million to $4,483.3 million, about 44% more, while salaries grew about 39%.

The FY24 dip is large in dollars. Contributions fell $408.2 million from FY23 to FY24, even as salaries rose, and then rose $828.7 million in FY25.

## Who Leads

![Retirement contributions per salary dollar: highest, FY25](images/theme_retirement_contributions_top.png)

Among the 62 departments with at least $20 million in salaries in FY25, the California Highway Patrol stands alone at about 50 cents per salary dollar. Next come Alcoholic Beverage Control at about 37 cents and Insurance, Fish and Wildlife and CAL FIRE at about 32 cents each. The Highway Patrol paid $888.3 million, about 19.8% of all contributions in the combined total, while accounting for about 11.7% of salaries. Without it, the combined ratio was about 25.9 cents in FY19 and 26.9 cents in FY25.

Below the Patrol, the chart is nearly flat, and that is the finding. Half of the 62 departments fell between about 27.8 and 29.4 cents, and 50 of the 62 were between 27 and 33 cents.

## The Year Every Rate Fell

The dips in the combined chart happen nearly everywhere. Of the 114 units with at least $1 million in salaries and a retirement line in each of FY23, FY24 and FY25, 113 recorded a lower ratio in FY24 than in FY23, and 112 recorded a higher one in FY25 than in FY24. The median went from about 29.0 cents to about 23.8 cents and back to about 28.5 cents. FY20 looks the same: of 107 units with at least $1 million in salaries and a retirement line in both FY19 and FY20, 105 recorded a lower ratio in FY20, and the median fell from about 27.9 cents to about 25.1 cents.

A drop that appears in more than a hundred ledgers in the same year points to something done centrally, such as a change in rates or a payment made outside department budgets, rather than to anything the departments chose. My understanding is that the state has at times made supplemental pension payments that reduce what departments are charged, but the ledger itself does not say why either year fell.

The low end has its own explanations. The Judicial Branch recorded about 9.9 cents, and my understanding is that judges belong to a separate retirement system. State Hospitals recorded about 19.1 cents, in part because its salaries include $362.6 million in the sub-category "Overtime, Holiday & Other," about 24% of its pay; measured against civil service pay alone, its contributions were about 25.3 cents. My understanding is that overtime is generally not counted toward a pension.

## The Tension: No Lever, or No Surprises?

The critical read is that departments are paying a growing pension bill they cannot influence. Contributions rose faster than salaries, a single department pays one dollar in five, and the swings come from decisions made elsewhere. The earlier installments [[pension-promise-compounds|The Promise That Compounds]] and [[calpers-seven-percent-bet|The Seven Percent Bet]] describe, from other sources, the liabilities behind these rates; a department budget absorbs the result without any say in it.

The generous read is that the uniformity is the system working. A rate set centrally and applied evenly means small commissions and large departments pay the same share for similar workers. The two dips also show that the state can lower what departments pay when it chooses to, and after FY24 the higher ratio returned the next year in almost every department.

## What the Data Doesn't Show

These figures are unaudited contributions, not pension benefits, funded ratios or the rates themselves. The combined chart sums the 133 departments with files for every year shown; the ranking chart draws on all 169 units with FY25 data, limited to those with at least $20 million in salaries. The repo's saved aggregates keep each department's 60 largest account values per year and fold the rest into "(other)," which matters little for a line this large but can hide it in very small offices; the totals are best read as lower bounds. Labels are truncated and can be recoded. The CSU campuses, the UC entry and the Lottery record nearly all spending in one interface account and show no retirement line. Corrections, Caltrans, Motor Vehicles and Water Resources are not in Open FI$Cal's department files, so several of the state's largest payrolls are missing. My understanding is that employee contributions withheld from pay are not in this line.

A cost that every department pays at nearly the same rate is, in practice, a decision made once for all of them. The ledgers show how faithfully it is carried out; where it is made, and on what terms, lies outside them.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/retirement-contributions.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-seventh installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
