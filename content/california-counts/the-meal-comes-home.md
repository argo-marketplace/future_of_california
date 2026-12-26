---
title: "California Counts: The Meal Comes Home"
date: 2026-12-25
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - department-4170
  - aging
---

# The Meal Comes Home

## The Department of Aging spent about 2.7 times as much in FY25 as in FY16, and spending on meals delivered to homes grew to almost four times its FY16 level while meals served in groups only doubled

The California Department of Aging funds services that help older adults live at home: meals, caregiver support, legal and ombudsman help, and counseling on health insurance. It delivers almost none of these itself. Outside this data, my understanding is that most of its money goes to local area agencies on aging; in the ledger, grants made up about 82% of FY25 spending. An earlier installment, [[elder-care-silver-tsunami|The Silver Tsunami]], described the demand side of elder care. The department's ledger in Open FI$Cal shows how one part of the supply has grown and who now pays for it.

## The Topline: Uneven Growth

![California Department of Aging total spending, FY16-FY25](images/aging_total_spending.png)

The department recorded $180.9 million in FY16, $221.1 million in FY17, $198.4 million in FY18, $405.7 million in FY19, $192.7 million in FY20, $354.2 million in FY21, $401.5 million in FY22, $536.6 million in FY23, $520.1 million in FY24 and $489.7 million in FY25. FY25 was about 2.7 times FY16 and about 9% below the FY23 peak.

The FY19 spike and FY20 dip are partly a matter of timing. June 2020, the last month of FY19, recorded $134.4 million, and July 2020, the first month of FY20, recorded negative $105.5 million, which looks like year-end entries being reversed. Read together, the two years average about $299.2 million.

## Meals

![California Department of Aging spending by category, FY16-FY25](images/aging_category_mix.png)

Nutrition is the largest sub-program, at $241.0 million in FY25, about 49% of spending and about three times the FY16 amount. Within it the balance shifted. "Home Delivered Nutrition" and "Congregate Nutrition," meals served in group settings such as senior centers, were both $39.9 million in FY16. By FY25 home-delivered meals were $154.4 million, about 3.9 times as much, while congregate meals were $78.9 million, about twice as much. The file does not count meals or the people who received them.

Other programs came and went. "Family Caregiver Services" first appears in FY22 at $27.3 million and was $39.5 million in FY25. "Community Based Adult Services" rose from $3.5 million in FY16 to $43.1 million in FY25, most of that after FY23. "Supportive Services" peaked at $195.5 million in FY23 and fell to $75.8 million in FY25. "Multipurpose Senior Services P" held near $23 million through FY20, reached $29.9 million in FY21, then fell to $3.1 million in FY22; I could not confirm from this file whether the program moved elsewhere.

## Who Pays

Federal funds paid about 74% of spending in FY16 and about 45% in FY25. The General Fund paid $41.5 million in FY16 and $255.8 million in FY25, about 6.2 times as much, and FY25 is the first year in the data in which it paid more than federal funds. A temporary fund, "HOME & COMMUNITY-BASED ARP," paid $51.3 million in FY22, $136.9 million in FY23 and $98.2 million in FY24, then negative $0.1 million in FY25, an accounting entry. Its end coincides with the drop in supportive services.

## The Office Itself

The department's own payroll is small but grew quickly. Personal services were $10.3 million in FY20 and $30.1 million in FY25, about 2.9 times as much. "Consulting & Professional Svcs" went from $0.5 million in FY16 to $64.3 million in FY24 and $44.0 million in FY25. In FY25 the largest piece of it was an account labeled "Health and Medical," at $34.2 million, which barely existed before FY24.

## The Tension: Growth or a Temporary Bump?

The critical read is that the department's recent growth leaned on one-time money, and the General Fund is now carrying a larger share as that money ends. A program that nearly tripled its own payroll and built up a consulting line in a few years may find those costs harder to unwind than the grants they support.

The generous read is that the shift toward home-delivered meals is what helping people age at home should look like, and the state has chosen to pay more of the cost itself rather than rely on federal funding. Most of the money still flows out to local agencies, and grants remained above 79% of spending in every year.

## What the Data Doesn't Show

This is unaudited, accounting-level data on inputs, not outcomes. It does not count meals, clients, caregivers or wait lists. It does not show how local agencies on aging spent the grants. It does not explain the drop in the Multipurpose Senior Services line or say what the "Health and Medical" account buys. Transaction counts jump from 199,388 in FY16 to 916,594 in FY17 and back to 99,986 in FY18, more likely a change in how payments were recorded than in services. FY25 figures may still change as year-end entries post.

A state that wants older residents to stay in their homes has to fund the services that make that possible, and in this department it is increasingly doing so with its own money. Whether that commitment holds as temporary funds run out is a test of how the state sets priorities when no new money arrives.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Department 4170, California Department of Aging, FY16 through FY25, files retrieved December 25, 2026; the [file list with checksums](https://github.com/argo-marketplace/future_of_california/blob/master/data/open-fiscal/departments/aging/manifest.json) lets anyone re-download and check a figure. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the two-hundred-first installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
