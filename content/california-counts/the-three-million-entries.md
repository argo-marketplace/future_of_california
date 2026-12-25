---
title: "California Counts: The Three Million Entries"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-3960
  - toxic-cleanup
---

# The Three Million Entries

## The Department of Toxic Substances Control doubled its spending in ten years, consulting nearly tripled, and a lead battery cleanup fund grew from nothing to a seventh of the total

The Department of Toxic Substances Control regulates hazardous waste, from the businesses that generate it to the facilities that treat and store it, and oversees the cleanup of contaminated land. An earlier installment, [[toxic-inheritance-cleanup|The Toxic Inheritance]], looked at the contaminated sites themselves. This one reads the department's own ledger in Open FI$Cal, which is unusual even before you look at the dollars: in FY25 it held 3,395,685 transactions, an average of about $127 each.

## The Topline: Doubled

![Department of Toxic Substances Control total spending, FY16-FY25](images/toxic_substances_control_total_spending.png)

The department recorded $216.8 million in FY16, $221.3 million in FY17, $268.3 million in FY18, $292.8 million in FY19, $282.3 million in FY20, $349.7 million in FY21, $369.9 million in FY22, $391.9 million in FY23, $434.3 million in FY24 and $431.2 million in FY25. FY25 was 1.99 times FY16, and spending fell year to year only twice, slightly in FY20 and FY25.

The transaction counts swing more than the dollars: 1,102,678 in FY20 and more than three million in each of the last two years, against about $1,557 per transaction at the Coastal Commission and $3,886 at the Department of Pesticide Regulation in FY25. Outside this data, my understanding is that the department charges staff time to individual cleanup sites so it can bill the parties responsible for them, which would generate many small entries. The file does not confirm that.

## What It Buys

![Department of Toxic Substances Control spending by category, FY16-FY25](images/toxic_substances_control_category_mix.png)

Consulting and professional services rose from $58.1 million in FY16 to $161.8 million in FY25, about 2.8 times as much, and from 26.8% of spending to 37.5%. Most of it sits in "Consult & Prof Svcs Extern Oth", which went from $41.5 million to $108.9 million. An "Engineering" account rose from $6.4 million to $30.1 million.

Personal services rose more slowly, from $117.1 million to $212.3 million, about 81%, and fell from 54.0% of spending to 49.2%. FY24 stands out, at $244.3 million, before a drop of $32.0 million in FY25. The file does not show why.

By program, the "Other Site Mitigation" line grew from $106.2 million to $191.8 million, about 81%. More than half of FY25 spending, $233.8 million, carries no program code at all.

Several lines record internal accounting rather than spending. From FY19 through FY21, "Internal Cost Recovery" entries of negative $106.9 million, negative $80.6 million and negative $64.0 million were partly matched by "Departmental Services" charges of $44.2 million, $45.1 million and $37.8 million. FY24 includes a "Departmental Services" entry of negative $54.8 million. These are allocations and reversals between accounts, not money returned to the state.

## Who Pays

Special funds paid 76.6% of spending in FY16 and 81.0% in FY25. The "Toxic Substances Control Accou" fund rose from $85.0 million to a peak of $194.2 million in FY24, then fell to $163.2 million. The "Hazardous Waste Control Accoun" fund went from $62.5 million to $89.4 million.

The fastest-growing source is the "Lead-Acid Battery Cleanup Fund". It recorded nothing in FY16, $10.0 million in FY21, $18.1 million in FY24 and $59.8 million in FY25, 13.9% of all spending. Outside this data, my understanding is that it pays for cleanup of lead contamination linked to battery recycling. A budget line labeled "BA State Operations-Support002" grew in step, to $61.0 million in FY25.

The General Fund paid $24.6 million in FY16, more than doubled to $53.5 million in FY18, peaked at $65.5 million in FY23 and paid $51.0 million in FY25. Federal funds were between $22.9 million and $37.9 million a year.

## The Tension: Contractors or Capacity?

The critical read is that the department's growth has leaned toward outside contracts, which grew far faster than staff, and that a cleanup agency spending more than a third of its budget on consultants has limited direct control over the pace and quality of the work. Much of the spending carries no program code, and the accounting is dense enough that a reader can trace dollars by fund far more easily than by site or outcome.

The generous read is that cleanup is engineering and fieldwork that the state was never meant to staff in full, and contracting lets the department scale up as funding arrives, as it did with the battery cleanup fund. Payroll still grew about 81%, General Fund support roughly doubled, and the department's dense ledger may reflect careful tracking of costs it intends to recover from polluters.

## What the Data Doesn't Show

These are unaudited, accounting-level records of inputs, not outcomes. The file does not show how many sites were investigated or cleaned up, how much the department recovered from responsible parties, or which contractors did the work. More than half of spending has no program code. The internal allocation entries make some category totals misleading on their own. FY25 figures may still change as year-end entries post.

The Department of Toxic Substances Control keeps one of the most granular ledgers in this series and one of the least legible. That combination says something about the difference between tracking money and being able to explain what it accomplished.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 3960, Department of Toxic Substances Control, FY16 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/toxic-substances-control/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-tenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
