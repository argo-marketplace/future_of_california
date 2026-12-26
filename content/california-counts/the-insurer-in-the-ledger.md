---
title: "California Counts: The Insurer in the Ledger"
date: 2026-12-26
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-8430
  - workers-compensation
---

# The Insurer in the Ledger

## State Fund recorded $28.2 billion from FY20 to FY25 on one account line paid from its own fund, and half of FY24's $7.3 billion came in two months

The State Compensation Insurance Fund sells workers' compensation insurance to California employers. My understanding is that it operates as a self-supporting public enterprise, paid for by premiums rather than taxes. Its Open FI$Cal entry, which begins in FY20, is among the largest in the portal, and also among the least detailed: billions of dollars a year, one account, one fund and one budget label.

## The Topline: Billions, Swinging

![State Compensation Insurance Fund total spending, FY20-FY25](images/state_fund_total_spending.png)

State Fund recorded $5,487.6 million in FY20, $4,408.4 million in FY21, $3,715.5 million in FY22, $3,046.3 million in FY23, $7,316.4 million in FY24 and $4,216.2 million in FY25. The six years add up to $28,190.3 million. FY23 was about 44% below FY20; FY24 was about 2.4 times FY23; FY25 was about 23% below FY20.

FY24 is unusual inside the year as well. March 2025 recorded $1,961.4 million and June 2025 recorded $1,706.0 million, together $3,667.4 million, about half of the year. The other ten months averaged $364.9 million, in line with monthly totals in other years.

## One Line, One Fund

![State Compensation Insurance Fund spending by category, FY20-FY25](images/state_fund_category_mix.png)

The category chart is a single bar because every dollar but a sliver sits in "SCO Inbound Interface Dept Exp" under "Other Items of Expense." The sliver is "Other Items of Expense - Misc," which records small negative accounting entries of $0.1 million to $0.4 million a year. My understanding is that the interface label marks entries that reach FI$Cal from the State Controller's systems rather than payments keyed in line by line.

The only payer is "State Compensation Insurance F," in the "Other NonGovt Cost Funds" group. The General Fund pays nothing. Every dollar also carries the budget reference "Non-BA Pension Benefits 901" and the program label "Unscheduled Items of Approp." I could not reconcile a pension label with an insurer's claims and costs from this file, and I would not read it as meaning that State Fund's spending is pension payments.

The transactions are large. FY20 has 8,138 of them, and later years between 2,447 and 3,722. The average entry grew from about $0.7 million in FY20 to about $3.0 million in FY24, and was about $1.1 million in FY25.

## The Tension: Public Money or Not?

The critical read is that one of the largest entries in the state's transparency portal cannot be read at all. A reader cannot tell claims from salaries, investments or transfers, and the one descriptive label does not seem to match the business. If State Fund is listed alongside departments, its line invites comparisons the data cannot support.

The generous read is that State Fund's money comes from the employers it insures, not from taxpayers, and that my understanding is it is overseen as an insurer and publishes its own financial statements. Listing it at all is a form of disclosure, and the swings, such as FY24's two very large months, more likely reflect large single transfers than changes in the work itself, though the file does not say.

## What the Data Doesn't Show

This is unaudited, accounting-level data. It does not show premiums collected, claims paid, reserves, investments, staff or the number of employers insured. It does not say whether the entries are payments to outside parties or movements between State Fund's own accounts. It does not explain the FY24 spikes or the pension label. FY25 figures may still change as year-end entries post.

State Fund sits at the edge of what counts as state spending: a public institution whose money is not appropriated and whose business looks more like a company's than an agency's. How a state should report such an institution, and how much of it the public should be able to see, is a question this one line raises and cannot settle.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 8430, State Compensation Insurance Fund, FY20 through FY25, files retrieved December 26, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/state-fund/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-seventy-seventh installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
