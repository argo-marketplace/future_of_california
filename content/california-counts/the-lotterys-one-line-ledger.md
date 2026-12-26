---
title: "California Counts: The Lottery's One-Line Ledger"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-0850
  - lottery
---

# The Lottery's One-Line Ledger

## Nearly every dollar the Lottery records in Open FI$Cal sits in a single account, so the file shows how much moved but almost nothing about what it bought

The California State Lottery sells scratchers and draw-game tickets and sends part of what it takes in to public schools. An earlier installment, [[lottery-ticket-to-nowhere|The Lottery Ticket to Nowhere]], looked at what that money does for education. This one reads the Lottery's own entries in Open FI$Cal, and they are unusually thin. In FY25 the Lottery recorded $2,144.3 million, and almost all of it went through one account with no detail beneath it.

## The Topline: A Peak and a Retreat

![California State Lottery Commission total spending, FY20-FY25](images/lottery_total_spending.png)

The Lottery recorded $1,885.3 million in FY20, $2,833.0 million in FY21, $3,207.7 million in FY22, $3,577.6 million in FY23, $2,702.4 million in FY24 and $2,144.3 million in FY25. FY23 was about 90% above FY20. FY25 was about 40% below that peak and about 14% above FY20.

The money does not arrive evenly. A single month, January 2023, recorded $1,357.2 million, about 42% of all of FY22. February 2024 recorded $904.7 million and March 2024 another $700.3 million, together about 45% of FY23. February 2025 recorded $722.5 million, about 27% of FY24. Months like these look like large periodic entries rather than a steady flow of purchases. Outside this data, my understanding is that both transfers to education and large jackpot payments tend to come in lumps, but the file does not say what any of these entries were.

## One Account, Two Lines

![California State Lottery Commission spending by category, FY20-FY25](images/lottery_category_mix.png)

The category chart has one color because the file has one category. Every dollar is "Operating Expense & Equipment" by type and "Other Items of Expense" by category. Within that, the account "SCO Inbound Interface Dept Exp" carries essentially the whole total each year, $2,144.3 million in FY25. The only other account, "Other Items of Expense - Misc," is a small negative every year, never more than $0.4 million, which is an accounting entry (a reversal or correction), not income. The fund is the "State Lottery Fund," with a "Special Deposit Fund" line that never exceeds $0.3 million in either direction.

The program field splits the money into two lines. "Unsched Items of Approp Cat 12" is the steadier line: $360.6 million in FY20 and $472.8 million in FY25, up about 31%, and between 19% and 22% of the total in those two years. "Unscheduled Items of Approp" carries nearly all of the swing, from $1,524.8 million in FY20 to $3,107.0 million in FY23, about twice as much, and back to $1,671.5 million in FY25. Both sit under budget references that begin "Non-BA," which I read as spending outside the annual Budget Act. The file does not explain what "Cat 12" is.

The entries also got larger and fewer. The Lottery posted 136,149 transactions in FY21 and 74,567 in FY25, about 45% fewer, while the average entry in FY23 was about 2.5 times the size of the average in FY20.

## The Tension: A Business or a Department?

The critical read is that a transparency portal exists so that a reader can see what the state spends money on, and for the Lottery it shows billions of dollars a year with no breakdown at all. Prizes, vendor contracts, advertising, staff and transfers to schools are all possible uses, and none can be told apart here. Other departments in this series show their payroll down to retirement and health benefits. The Lottery's file has no personnel line at all.

The generous read is that the Lottery runs more like an enterprise than an agency, outside the Budget Act, and my understanding is that it publishes its own audited financial statements. A single interface account is what a summary feed from another set of books would look like, and it avoids keying the same entries twice. The steady "Cat 12" line and the falling count of entries could reflect a cleaner feed rather than less activity. A reader who wants the detail may have somewhere else to look. This portal is just not that place.

## What the Data Doesn't Show

Open FI$Cal notes that its Lottery data represents only a portion of Lottery expenditures and excludes prizes paid by retailers and compensation paid to retailers. The file does not separate prizes, retailer costs, staff, vendors or transfers to education. It names no payees. It shows no ticket sales or other revenue, so no payout rate can be worked out from it. The two program lines are not explained. These are unaudited, accounting-level entries that record money moving, not what it achieved. FY25 figures may still change as year-end entries post.

An organization can record more than $2 billion a year in the state's own ledger and still be close to invisible in it. Whether that matters turns on whether Open FI$Cal is meant to be the one place where all state spending can be read, or one window among several, each showing a different part of the house.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 0850, California State Lottery Commission, FY20 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/lottery/manifest.json) lets anyone re-download and check a figure. Open FI$Cal notes that its Lottery data [represents only a portion of Lottery expenditures](https://open.fiscal.ca.gov/included_dept.html) and excludes prizes paid by retailers and compensation paid to retailers. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-twelfth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
