---
title: "California Counts: The Year-End Month"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - cross-department
  - fiscal-timing
---

# The Year-End Month

## June's share of the year's spending fell from about a fifth in FY20 and FY21 to 11.5% in FY25, and most of the earlier peak was Department of Education entries that reversed the following July

June is the last month of California's fiscal year, so it is when departments close their books; my understanding is that grants are recorded as owed, accruals are posted and costs are moved between accounts before the year is final. If spending were spread evenly, June would hold about 8.3% of a year. This installment measures how much of each year's net spending these ledgers place in June. The answer is mostly a story about timing, and about one department's year-end entries.

## The Topline: A Peak, Then a Fade

![Share of the year's spending posted in June, 133 departments combined, FY19-FY25](images/theme_june_spending_total.png)

Across the 133 units with files for every year, June held 16.1% of net spending in FY19, 20.1% in FY20 and 20.8% in FY21. The share then fell to 15.3% in FY22, 12.8% in FY23, 11.3% in FY24 and 11.5% in FY25. In dollars, June recorded $50.7 billion in FY19, $94.8 billion in FY20, $77.7 billion in FY21 and $54.4 billion in FY25.

## The Department of Education's Junes

The peak belongs mostly to one ledger. The Department of Education posted $58.3 billion in June of FY20, about 53.8% of its year, and $49.9 billion in June of FY21, about 67.2%. Those two months were about 61.5% and 64.3% of all June spending in the combined total. In FY25 Education's June was $16.4 billion, 19.6% of its year and about 30.1% of the combined June.

Much of each large June came back out a month later. The July after Education's FY20 June, which opens FY21, carries a negative $46.9 billion; the July after its FY21 June carries negative $36.7 billion. Those reversals are large enough to make the combined July negative in both years, at negative $25.3 billion and negative $23.3 billion. The pattern has shrunk since: negative $8.2 billion, $4.5 billion and $5.0 billion in the next three Julys. [[a-hundred-billion-that-wasnt|A Hundred Billion That Wasn't]] traced how the department's books record more grants than it pays.

Without Education, the June share of the other 132 units was 16.3% in FY19 and between 9.0% and 11.6% in every year after. FY19's high figure has its own cause. The Employment Development Department posted $7.8 billion in April 2020, $15.6 billion in May and $18.9 billion in June, against $1.0 billion to $1.6 billion in each of the nine months before, so FY19's June was a surge in activity rather than a year-end entry.

## Who Posts the Most in June

![Share of FY25 spending posted in June: highest](images/theme_june_spending_top.png)

The ranking chart covers the 108 units that spent at least $50 million in FY25, leaving out shares above 105%, which come from net totals shrunk by offsetting entries. The Commission on Teacher Credentialing, at 125.9%, is one of those ([[the-june-grants|The June Grants]]). The median unit posted about 10.2% of its year in June, close to an even spread, and 11 units, Teacher Credentialing among them, posted more than a quarter.

At the top, the California State University system unit recorded $143.8 million in FY25, all of it in June, after five years of near-zero totals. The Department of Human Resources posted 84.0%, the ScholarShare Investment Board 69.6%, the Health Facilities Financing Authority 54.7% and the transportation agency secretary's office 49.5%.

The Department of Human Resources shows the cleanest version of the June-July cycle. Its June share was between 80.3% and 84.4% in every year from FY19 to FY25. In June 2025 it posted $655.7 million; July 2025 carries negative $627.6 million, October 2025 a positive $638.7 million, and June 2026 another $740.8 million against a year's net total of $881.5 million. A recurring entry that is booked, reversed and booked again inflates June while its other months each record between about $11 million and $18 million. [[mostly-other-peoples-money|Mostly Other People's Money]] read that ledger.

## The Tension: Rush or Routine?

The critical read is that a high June share is the familiar picture of a year-end rush, with departments committing money before it lapses. A fifth of the combined year in one month, and two-thirds of Education's, invites the question of how much spending is shaped by the calendar rather than by need.

The generous read, which the data supports more directly, is that most of the June bulge is accounting rather than activity. Entries that reverse the next month, recurring year-end accruals and a single department's grant bookkeeping explain most of the peak, and outside Education the June share has sat near 10% for five years. On that reading, the falling combined share is a change in how one ledger closes its year.

## What the Data Doesn't Show

The combined chart sums the 133 units with files for every year from FY19 through FY25, and the ranking chart uses all 169 units with FY25 data, filtered by size. This measure reads the monthly totals file, which holds every row's month and is not subject to the repo's 60-value limit on account and fund columns. Shares are taken against net totals, so offsetting entries can push a unit's June above 100% or below zero. Because the measure uses months rather than accounts, truncated or recoded account labels do not affect it, and units that put nearly everything in one interface account, such as the CSU campuses, the UC entry and the Lottery, are measured like any other. Accounting periods mark when an entry was posted, not when goods arrived or a service was delivered. FY25's June entries may reverse in July 2026, which falls in FY26 and outside these files. Caltrans, Corrections, Motor Vehicles and Water Resources are not in Open FI$Cal's department files.

When the timing of a year's spending depends on how a few large ledgers close their books, monthly totals tell a reader more about accounting practice than about the pace of public work. That gap matters for anyone trying to use these files to watch government in real time.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal, as saved in the repo's [department aggregates](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments), each with a file list and checksums; files retrieved December 12, 25 and 26, 2026. This post's measure is defined in [its theme file](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/themes/june-spending.json). Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-forty-second installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
