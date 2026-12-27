---
title: "California Counts: The Consultants Who Weren't"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - line-items
  - consulting
---

# The Consultants Who Weren't

## State consulting spending more than doubled in the files, but two departments that mostly pay for care account for 88% of the increase

This installment qualifies a finding from an earlier one. In [[what-the-ledgers-add-up-to|What the Ledgers Add Up To]], this series reported that state departments went from recording less in consulting than in payroll to recording far more. That post covered 86 departments and this one covers 132, but the result is the same. The arithmetic was right and the picture it gave was not. Across 132 departments, "Consulting & Professional Svcs" did go from $14.2 billion in FY19 to $32.0 billion in FY25. Most of that money appears to have nothing to do with consultants.

## The Topline: Two Departments and Everyone Else

![Consulting and professional services, FY19-FY25](images/line_consulting_total.png)

The Department of Developmental Services recorded $18,688.6 million in this category in FY25, about 58% of the total. An earlier installment, [[a-bill-paid-as-consulting|A Bill Paid as Consulting]], concluded that this is how the state's books record services for Californians with developmental disabilities, delivered through regional centers.

The Department of Social Services went from $184.8 million in FY21 to $3,795.3 million in FY22 and $4,506.9 million in FY25. The jump came as child care programs moved into the department, and [[the-caregivers-department|The Caregivers Department]] read it as payments to child care contractors.

Take both out, and what remains went from $6,712.6 million in FY19 to $8,818.4 million in FY25, about 31% more. That is real growth, and it is far smaller than the 125% in the headline total.

## The Ratio That Stopped Moving

![Consulting per dollar of salaries and benefits, FY19-FY25](images/line_consulting_ratio.png)

Across all 132 departments, consulting went from $0.90 per dollar of salaries and benefits in FY19 to $1.45 in FY25. Without the two, it went from $0.45 to $0.42. Payroll at those 130 departments grew about 40%, faster than their consulting did. For most of state government, contractors did not outgrow employees over this period.

The bump in FY21, to $0.73, has a similar explanation. The Department of Housing and Community Development recorded $4,116.4 million of consulting that year, compared with $90.7 million the year before and $42.7 million in FY25. The timing fits the state's emergency rent relief program, though the data does not say so.

## What Is Left Is Still Large

The remaining $8,818.4 million includes work that is plainly contracted. The High-Speed Rail Authority recorded $1,578.2 million in FY25, Covered California $816.6 million, CAL FIRE $731.6 million and State Hospitals $634.8 million. State Hospitals stands at about 3.0 times its FY19 level, which is a trend worth a closer look on its own.

## The Tension: A Bad Label or a Hidden Bill?

The critical read is that a public ledger in which $23.2 billion of apparent care is filed under consulting is failing at its main job. Anyone who downloads this file to study outsourcing, as this series did, will reach a dramatic conclusion and be mostly wrong. The mislabeling also hides the care itself, which is a far more important number.

The generous read is that the label is technically accurate. Regional centers and child care agencies are outside organizations paid under contract for professional services. The accounting code was built to describe how money leaves the state, and it was never meant to describe what the money does.

## What the Data Doesn't Show

This data does not identify contractors or describe their work, so the readings above rest on timing, program names and the size of the figures. Other departments may also have services filed as consulting, which would make the remaining total too high. Technology and construction contracts can appear in this category or in others. The departments of Corrections and Rehabilitation, Transportation, Motor Vehicles and Water Resources do not publish department spending files on the portal, so they are missing from every figure here. FY25 figures may still change as year-end entries post.

It would be satisfying to end with the true cost of consultants in California state government. Within this category and these departments, my best estimate is no more than the $8.8 billion that is left, and possibly a good deal less.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Figures cover the 132 departments with files for every year from FY19 through FY25, leaving out the Department of Rehabilitation, whose FY19 is only partly recorded. Files retrieved December 12, 25 and 26, 2026; the [department aggregates with checksums](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments) let anyone re-download and check a figure, and `scripts/open_fiscal/lines.py` reproduces the totals and charts. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-thirteenth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
