---
title: "California Counts: The Retiree Health Switch"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - retiree-health
---

# The Retiree Health Switch

## Employer payments to prefund retiree health care ran $331.0 million to $401.6 million a year from FY21 through FY24 and fell to $73.7 million in FY25, three-quarters of it at one department

Retired state workers keep health coverage, and the cost of that promise is known as OPEB, short for "other postemployment benefits." Prefunding means paying into a fund now, while employees are still working, rather than covering premiums only as retirees draw them; my understanding is that the payments go into a trust fund held for that purpose. In Open FI$Cal the payments appear as "OPEB Employer Contribution." Across 133 departments, the line switched on in FY21 and nearly off in FY25.

## The Topline: On, Then Mostly Off

![Retiree health prefunding (OPEB employer contributions), 133 departments combined, FY19-FY25](images/theme_opeb_total.png)

The combined total was $23.4 million in FY19, $111.3 million in FY20, $331.0 million in FY21, $343.0 million in FY22, $372.3 million in FY23, $401.6 million in FY24 and $73.7 million in FY25. FY25 was about 82% below FY24, a drop of $327.9 million. Over the four full years, FY21 through FY24, the line recorded $1,447.9 million.

Measured against salaries, prefunding ran about 2.7 to 2.8 cents per salary dollar in each year from FY21 through FY24 and about half a cent in FY25.

## Who Leads

![Retiree health prefunding (OPEB employer contributions): top departments, FY25](images/theme_opeb_top.png)

In FY25 the Employment Development Department recorded $54.6 million, about 74.2% of the combined total. The next four were the Highway Patrol at $3.9 million, State Hospitals at $1.7 million, Public Health at $1.4 million and the Franchise Tax Board at $1.2 million. Only five units recorded $1 million or more, compared with 47 in FY24.

The drop at the former leaders was steep. The Highway Patrol recorded $46.6 million in FY24, State Hospitals $34.8 million and CAL FIRE $41.0 million; CAL FIRE shows no line in FY25; the part of its "General Benefits" not covered by other named lines is about $4.0 million, so any contribution that year was at most that. Outside EDD, the combined line went from $338.9 million to $19.0 million, a fall of about 94%.

## When the Line Switched On

In FY19 only five units recorded the line at all: EDD at $14.2 million, Consumer Affairs at $6.0 million, the State Controller's Office at $2.3 million, Real Estate at $0.7 million and Community Services and Development at $0.2 million. In FY21, 135 units did. A jump like that could be a relabeling, but the broader category says otherwise. The sub-category "General Benefits," which holds this line along with health insurance and payroll taxes, rose $333.6 million from FY20 to FY21, more than the $219.7 million increase in OPEB, while "Health Insurance" rose $27.9 million.

The same check works in reverse for FY25. "General Benefits" fell $184.5 million that year even though "Health Insurance" rose $94.0 million. So the FY25 decline is not an artifact of how the repo saves small lines; the money stopped going out. Outside this data, my understanding is that the state's budget can suspend the employer share of prefunding in a tight year, which would produce this shape, but the ledger itself does not say why.

## The Department That Kept Paying

EDD does not follow the pattern. Its contributions were $14.2 million in FY19, $99.9 million in FY20 (about 89.8% of that year's combined total), $62.3 million in FY21, $18.2 million in FY22, $52.7 million in FY23, $62.6 million in FY24 and $54.6 million in FY25. Against its salaries, that was about 13.5 cents per dollar in FY20 and about 7.1 cents in FY25, while the median among departments with at least $20 million in salaries was about 2.5 cents in FY24. The file does not explain the difference, and the department's own installment, [[the-interest-on-the-pandemic|The Interest on the Pandemic]], did not take up this line.

## The Tension: Deferral or Relief?

The critical read is that prefunding is the discipline that keeps a promise from becoming a debt, and switching it off pushes the cost of today's workforce onto future budgets. Pensions went through the same cycle, as an earlier installment, [[pension-promise-compounds|The Promise That Compounds]], described from other sources; a retiree health promise without a funding stream is the same kind of obligation.

The generous read is that pausing a deposit is not cutting a benefit. Four years of contributions totaling $1,447.9 million were made, a budget under pressure can reasonably defer a payment into a long-horizon fund before it cuts a current service, and a line that switched on once can switch on again. The ledger shows the switch, not whether it stays off.

## What the Data Doesn't Show

These figures are unaudited employer payments; they show nothing about the fund's balance, its investment returns, retirees' premiums or employee contributions toward the same fund. The combined chart covers the 133 departments with files for every year from FY19 through FY25, and the ranking chart all 169 units with FY25 data. The repo's saved aggregates keep each department's 60 largest account values per year and fold the rest into "(other)," so once these amounts became small, large departments may have stopped showing them: 126 units still record some FY25 amount, and the true FY25 total is likely somewhat higher than shown. Labels are truncated and can be recoded. The CSU campuses, the UC entry and the Lottery record nearly everything in one interface account and show nothing here. Corrections, Caltrans, Motor Vehicles and Water Resources are not in Open FI$Cal's department files.

A long-term promise is only as steady as the yearly decision to fund it. These ledgers record that decision taking effect across the departments at once, first in FY21 and again in FY25, and they leave open when it will next be made.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/opeb.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-eighth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
