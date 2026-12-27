---
title: "California Counts: Renting the Software"
date: 2026-12-27
tags:
  - spending
  - open-fiscal
  - data-journalism
  - california-counts
  - line-items
  - information-technology
---

# Renting the Software

## Technology spending nearly doubled across state departments, and $239.9 million of software subscriptions is not even counted in the technology line

State technology usually makes news one failed project at a time. The steadier story is in the monthly bills. Across 132 departments the "Information Technology" category went from $381.8 million in FY19 to $725.2 million in FY25, about 90% more. That figure is also too low, because two of the newest kinds of software spending are recorded outside it.

## The Topline: Growth With One Pause

![Information technology spending, FY19-FY25](images/line_technology_total.png)

The category recorded $381.8 million in FY19, $454.3 million in FY20, $515.2 million in FY21, $460.8 million in FY22, $590.1 million in FY23, $647.3 million in FY24 and $725.2 million in FY25. The Employment Development Department spent the most in FY25, going from $22.2 million to $103.1 million over the period. CAL FIRE grew even faster, from $17.2 million to $93.7 million. The growth was wide as well as steep, with 87 departments spending more in FY25 than in FY19 and 42 spending less.

## Paying to Keep It Running

![Software upkeep, subscriptions and data centers, FY19-FY25](images/line_technology_kinds.png)

The largest account inside the category is software maintenance, the recurring fee for keeping existing systems supported. It went from $180.9 million in FY19 to $437.6 million in FY25, about 2.4 times its starting level, and made up about 60% of the category.

The state's own shared data centers did not grow with it. Departments paid them $184.8 million in FY19 and $181.0 million in FY25, a decline of about 2%.

## The Part That Isn't Counted

A new account, "Info Tech Service-Subscription," appears in FY22 at $36.2 million and reaches $170.4 million in FY25. A second, "Right-to-use SBITA-Amortizable," covers longer subscription agreements that accounting rules now treat somewhat like leases, and it reached $69.4 million. Neither one carries a category in the files, so neither is in the total above. Adding both brings FY25 technology spending to $965.1 million, about 2.5 times the FY19 level.

The Franchise Tax Board shows why this matters. Its technology category fell from $45.2 million in FY19 to $14.7 million in FY25, which looks like a steep cut. In the same year it recorded $31.8 million in subscriptions and $24.9 million in subscription agreements. Counted together, its spending rose to $71.4 million.

## The Tension: Locked In or Kept Up?

The critical read is that the state increasingly rents what it used to own, and rent does not end. Maintenance and subscription fees renew every year, and a department that depends on a vendor's system has little leverage when the price goes up. The public ledger makes this harder to see by leaving the newest spending unlabeled.

The generous read is that this is how software is now sold, to governments and everyone else. Subscriptions arrive with security updates, they can be cancelled, and they avoid the enormous custom projects that have gone wrong for the state before. A rising maintenance bill can also mean that systems are finally being maintained.

## What the Data Doesn't Show

This data does not name products, vendors or users, and it does not say whether a system works. Large technology projects built by outside firms are often recorded as consulting, so even the higher figure understates what the state spends. The departments of Corrections and Rehabilitation, Transportation, Motor Vehicles and Water Resources do not publish department spending files on the portal, so they are missing from every figure here. The saved totals keep each department's 60 largest accounts, so in any one year up to $1.9 million of software maintenance could be missing, along with up to $13.6 million of subscriptions. FY25 figures may still change as year-end entries post.

Each of these renewals is small enough to approve without much discussion. Together they have become a line of about $1.0 billion, and the ledger does not yet have a consistent name for it.

---

*Data source: [Open FI$Cal department spending files](https://open.fiscal.ca.gov/dept_spending_transaction.html), California's financial transparency portal. Figures cover the 132 departments with files for every year from FY19 through FY25, leaving out the Department of Rehabilitation, whose FY19 is only partly recorded. Files retrieved December 12, 25 and 26, 2026; the [department aggregates with checksums](https://github.com/argo-marketplace/future_of_california/tree/master/data/open-fiscal/departments) let anyone re-download and check a figure, and `scripts/open_fiscal/lines.py` reproduces the totals and charts. Fiscal years are labeled by the year they begin, so FY25 runs July 2025 through June 2026. Analysis performed in Python. All figures are unaudited expenditure data.*

*This is the three-hundred-twelfth installment of California Counts.*

*Disclosure: This post was drafted with the assistance of an AI agent (Claude) and has not been independently verified by a human editor.*
