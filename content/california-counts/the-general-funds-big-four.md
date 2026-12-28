---
title: "California Counts: The General Fund's Big Four"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - general-fund
---

# The General Fund's Big Four

## Four departments took 85% of the General Fund's growth from FY19 to FY25, while among the largest units the share of spending it paid ranged from zero to 100%

The General Fund is the state's main account; my understanding is that it is filled mostly by broad taxes, unlike the fees, bonds and federal grants that arrive tied to a purpose. The share a department draws from it says how much of its work rests on the state's most flexible money. The series overview, [[what-the-ledgers-add-up-to|What the Ledgers Add Up To]], gave the combined share for FY19 and FY25. This installment goes department by department, and finds the growth concentrated in four places and the reliance on the fund spread very unevenly.

## The Topline: Above Half for One Year

![General Fund share of spending, 133 departments combined, FY19-FY25](images/theme_general_fund_share_total.png)

The combined share did not climb in a straight line. It fell to 33.4% in FY20, when federal money swelled the denominator, rose to 43.8% in FY21 and peaked at 51.4% in FY22, the only year in which the General Fund paid more than half of what these 133 units spent. It then settled at 45.2% in FY23, 44.6% in FY24 and 47.7% in FY25.

## Four Departments Carry It

Across the 133 units, General Fund spending rose by $100.4 billion from FY19 to FY25. Four departments account for $85.5 billion of that, about 85.1%:

| Department | FY19 | FY25 | Increase | Share of increase |
|---|---|---|---|---|
| Health Care Services | $24.5B | $52.3B | $27.8B | 27.6% |
| Social Services | $18.8B | $43.2B | $24.4B | 24.3% |
| Education | $51.7B | $73.7B | $22.0B | 21.9% |
| Developmental Services | $7.8B | $19.2B | $11.4B | 11.3% |

Those four held 81.7% of the General Fund dollars in FY19 and 83.2% in FY25, so the fund became slightly more concentrated as it grew. Health Care Services drew about 2.13 times as much General Fund money, but its share of its own spending moved only from 24.7% to 27.2%, because the rest of its ledger grew almost as fast.

For the other 129 units the picture is different. Their combined spending barely moved, from $111.6 billion to $112.3 billion, while their General Fund dollars went from $23.1 billion to $38.0 billion, about 1.65 times. So their General Fund share rose further than the big four's, from 20.7% to 33.8%: the fund replaced other money more than it added to the total.

## Who Leans on It Most

![General Fund share of spending: largest departments by GF, FY25](images/theme_general_fund_share_top.png)

The ranking chart covers the 49 units, out of 169, that spent at least $500 million in FY25. The Student Aid Commission recorded 100.0% of its spending from the General Fund, Developmental Services 99.6%, the Franchise Tax Board 96.7%, the University of California entry 95.7%, State Hospitals 93.5% and the Community Colleges Chancellor's Office 93.4%. Twenty of the 49 drew more than half their spending from the fund.

At the other end, 16 of the 49 drew less than 10%. The Lottery, the State Compensation Insurance Fund and the High-Speed Rail Authority recorded none. The Department of Consumer Affairs recorded about $6,000 against $695.2 million in spending, the Highway Patrol 0.8% and the Employment Development Department 3.5%.

## Who Moved Onto It, and Who Moved Off

Some departments changed category. The California State Transportation Agency secretary's office went from 3.3% in FY19 to 56.8% in FY25, as its General Fund lines rose from $9.7 million to $894.0 million. Housing and Community Development went from 15.9% to 53.2% ([[housing-goes-on-the-general-fund|Housing Goes on the General Fund]]), and Health Care Access and Information from 17.9% to 58.8%.

Others moved the other way. CAL FIRE's share was 92.4% in FY24 and 69.6% in FY25, as its General Fund lines fell from $4.3 billion to $3.0 billion and its "Greenhouse Gas Reduction Fund" lines rose from $282.0 million to $1.2 billion. The four CSU campuses on the chart were between 78.3% and 90.1% in FY22 and between 62.1% and 67.7% in FY25. Child Support Services fell from 32.0% to 7.7% while its General Fund dollars rose slightly, because a "Child Support Payment Trust Fu" line, near zero from FY19 through FY21, records about $2.75 billion a year from FY22 and enlarges the base.

## The Tension: Concentration or Commitment?

The critical read is that the state's most flexible money is not very flexible. Health care, social services, schools and developmental services absorbed most of the growth, and those programs carry caseloads and formulas that are hard to cut quickly. When the General Fund tightens, the other 129 units, which have been leaning on it more each year, are the ones with the least protected claims.

The generous read is that this is the fund doing what it is for. The largest programs serve the most people, so they should draw most of the money, and departments moving onto the General Fund, such as housing and transportation, reflect choices to fund work that fees and bonds were not covering. A falling share, as at CAL FIRE, can mean another fund took on part of the bill rather than that support was withdrawn.

## What the Data Doesn't Show

The combined chart sums the 133 units with files for every year from FY19 through FY25; the ranking chart draws on all 169 units with FY25 data. The saved aggregates keep each department's 60 largest values per column per year and fold the rest into "(other)", but fund groups are few, so this measure is close to complete. Shares are computed on net totals, so large negative entries can push a year's share below zero or above 100%, as at CSU Long Beach in FY23. The data does not show appropriations, reserves or the fund's revenue, only what departments spent from it. Fund labels are truncated and can be recoded between years. Units that put nearly everything in one interface account, including the CSU campuses, the UC entry and the Lottery, still report their funds, so they appear here even though they show almost nothing in line-item themes. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files, and their General Fund spending is missing here.

A share is a ratio of two choices, what the Legislature puts in and what other funds bring. The ledgers show the second number moving as much as the first, which leaves open how much of the General Fund's rising share is a decision and how much is what remained when other money came and went.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/general-fund-share.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-thirty-seventh installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
