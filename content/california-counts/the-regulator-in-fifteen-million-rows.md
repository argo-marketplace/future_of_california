---
title: "California Counts: The Regulator in Fifteen Million Rows"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-0845
  - insurance
---

# The Regulator in Fifteen Million Rows

## The Department of Insurance's own operations grew about a third, most of its tripled total is a deposit fund, and its files hold far more entries than its size would explain

The Department of Insurance licenses insurers and agents, reviews rates, handles consumer complaints and investigates insurance fraud. An earlier installment, [[insurance-uninsurable-state|The Uninsurable State]], looked at the market it regulates. This one reads its ledger, which has two oddities. Its headline total about tripled from FY19 to FY25, mostly because of a fund that holds deposits rather than paying for the department's work. And its seven yearly files add up to about 22.1 GB, with 15,381,272 entries in FY22 alone.

## The Topline: A Jump That Isn't Operations

![Department of Insurance total spending, FY19-FY25](images/insurance_total_spending.png)

The department recorded $206.9 million in FY19, $285.4 million in FY20, $277.3 million in FY21, $513.0 million in FY22, $624.8 million in FY23, $630.3 million in FY24 and $627.5 million in FY25.

Most of the jump from FY21 to FY22 comes from the "Securities Cash Deposit" fund, recorded in an account called "Other Deductions (Unspecified)." It was negative $85.3 million in FY19, zero in FY20 and FY21, then $204.5 million in FY22, $297.6 million in FY23, $310.1 million in FY24 and $241.9 million in FY25, about 39% of that year's total. It takes only between 152 and 238 entries a year. The negative FY19 figure is an accounting entry, not income. Outside this data, my understanding is that insurers place deposits with the state as a condition of doing business, and these lines would be movements of that money rather than spending on regulation, but the file does not say so.

Without that fund, the department went from $292.2 million in FY19 to $385.6 million in FY25, about 32% more.

## What It Buys: Fraud Grants and Staff

![Department of Insurance spending by category, FY19-FY25](images/insurance_category_mix.png)

Personal services rose about 23%, from $175.2 million to $214.9 million. "Grants and Subventions - Gov" rose from $73.1 million in FY19 to $124.7 million in FY25, and most of that came in a single year: the line was $69.5 million in FY24, so FY25 was about 79% higher. The program "Fraud - Workers' Compensation" moved with it, from $72.3 million to $127.3 million. Outside this data, my understanding is that much of this money goes to county district attorneys to prosecute insurance fraud. The file does not name recipients.

Among the regulatory programs, "Rate Regulation" grew fastest, about 45%, from $30.7 million to $44.4 million. "Consumer Svcs Market Conduct" grew about 24% and "Licensing" about 13%. The "Insurance Fund" paid $381.6 million in FY25; the General Fund paid $4.0 million, down from $14.5 million in FY19. Negative "Internal Cost Recovery" lines (negative $44.2 million in FY25) are accounting entries that offset an equal "Indirect Distributed Cost" charge for overhead.

## Fifteen Million Rows

The department posted 2,359,178 transactions in FY19, 5,318,336 in FY20, 14,123,619 in FY21, 15,381,272 in FY22, 8,374,453 in FY23, 4,823,098 in FY24 and 3,887,727 in FY25. For comparison, the Department of Industrial Relations, which recorded $1,182.8 million in FY22, posted 906,719 entries that year. Insurance posted about 17 times as many entries for less than half the dollars.

The volume concentrates in a few places. The "Licensing" program had 84,347 entries in FY19 and 8,560,877 in FY22, about 101 times as many, while its dollars barely moved ($36.7 million and $38.4 million). The overhead account "Indirect Distributed Cost" went from 45,041 entries in FY19 to 1,166,281 in FY22. Payroll accounts did the same: in FY21, "OASDI" had 603,604 entries for $5.5 million and "Medicare Taxation" had 512,775 for $1.7 million.

There is also a monthly pattern. From FY20 on, every month of every year posted more entries than the month before: in FY21, 200,072 in July and 2,022,641 in June. My guess, and it is only a guess, is that payroll and overhead costs were being split across many cost codes in small pieces, or posted again each month. The count has fallen about 75% since FY22, which suggests the practice is fading, but it has not returned to the FY19 level.

## The Tension: Noise or Signal?

The critical read is that a department of this size should not need 15 million ledger lines to record half a billion dollars. The FY22 file alone is about 6.3 GB, beyond what most readers can open. On top of that, the headline total about tripled because of a deposit fund, so the simplest number anyone would quote about this department makes it look as if it grew about 203% when its operations grew about 32%.

The generous read is that the core work grew modestly and in the places a regulator would want: rate review and fraud prosecution. Fine-grained cost allocation, if that is what this is, may be how the department tracks its costs against the different fees and assessments that, as I understand it, fill its fund. And the deposit fund is labeled separately and easy to set aside once you know to look.

## What the Data Doesn't Show

This data does not show rate filings reviewed, complaints handled, licenses issued or fraud cases prosecuted. It does not name grant recipients. It does not explain the deposit fund or say whose money it holds. It cannot show why the entry counts rose and fell; the explanation above is a guess. FY20 and FY21 each end with a large negative June (negative $205.4 million and negative $162.6 million), year-end accounting entries the file does not describe. These are unaudited, accounting-level figures, and FY25 may still change as year-end entries post.

A transparency file is only as useful as its shape allows. When one department's files are about five times the combined size of those for the Lottery, Industrial Relations, the Military Department and Alcoholic Beverage Control, two of which spend several times as much, the question is not just what it spent, but whether anyone outside the building can practically check.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 0845, Department of Insurance, FY19 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/insurance/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-fourteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
