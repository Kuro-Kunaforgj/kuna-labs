# Zomato order audit

Academic team project · independent audit · Python · pandas · scikit-learn

**10,000 unique orders**

## How much can repeated orders distort reporting?

I compared the workbook total of ₹18,743,281 across 11,867 rows with ₹15,836,756 across unique orders. These figures include every order status.

## Result

The dashboard counts each order once, avoiding ₹2,906,525 in double counting. It separates 108 conflicting dates and three conflicting statuses instead of choosing a row arbitrarily.

[Read the runnable example](../analysis/orders.py)

## Why the same order appears twice

A restaurant can have several cuisine labels. When restaurant attributes are merged with transaction records, a single purchase can occupy multiple rows. A ₹500 order listed twice then contributes ₹1,000 to a simple column sum. I checked each ID for consistent amounts, ratings and durations before reducing it to one order.

## Reading the dashboard

Choose Delivered to isolate fulfilled orders. That subset accounts for ₹5,300,108 in recorded order value. The full total includes cancellations and orders still in transit. Unknown dates and ambiguous statuses remain visible rather than being guessed. The export contains summaries without individual order details.

## Reconcile the order ledger

The merged rows sum to ₹18,743,281. Counting each order once gives ₹15,836,756. The raw sum overstated the order total by about 18.35% relative to the corrected figure. Inspect each status below.

| Measure | Orders by status |
| --- | ---: |
| Delivered | 3,364 |
| Cancelled | 3,258 |
| In transit | 3,375 |
| Conflicting | 3 |

### Delivered

**₹5,300,108**

The fulfilled subset is the appropriate starting point for reviewing delivered order value. It still excludes information needed to determine net revenue, such as refunds and fees.

> 3,364 orders · ₹1,575.54 per order

### Cancelled

**₹5,128,409**

Cancellations represent customer demand that did not reach delivery. Separating them prevents an operations dashboard from treating the full order amount as completed business.

> 3,258 orders · 32.58% of the ledger

### In transit

**₹5,401,087**

These orders were still open at the snapshot. A later extract should match on order ID before changing status so the same order never enters the total twice.

> 3,375 orders · 33.75% of the ledger

### Conflicting status

**₹7,152**

Three orders carry inconsistent status labels. Their amounts agree, so they belong in the overall total while their status remains unresolved. Date conflicts need a separate review before monthly grouping.

> 3 orders · 3,364 + 3,258 + 3,375 + 3 = 10,000

## Next check

An operations lead can use the full ledger to study demand and the delivered subset to study fulfillment. I would reconcile order counts and value independently each time the source changes.

## Evidence and scope

Recalculated from the merged order workbook and the portfolio’s order-level summaries. Values represent orders, not settled revenue.

[All projects](../README.md)
