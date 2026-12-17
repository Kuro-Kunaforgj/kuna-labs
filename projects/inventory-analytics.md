# Inventory and fulfillment

Sri Harsha Enterprises · Sales and Data Analyst – Inventory & Business Systems · SQL · Excel · Power BI

**23,000+ sales records**

## How did we keep stock counts current as purchases and sales came in?

I led the team that built a sales and inventory application for a distributor of biodegradable tableware and food products. The system connected 23,000+ sales records with customers, suppliers, invoices, payments and outstanding balances.

## Result

Each purchase increased stock and each sale reduced it. This reduced manual inventory work. I connected Power BI directly to the database, shortening the time needed to prepare sales and inventory reports.

[Read the runnable example](../analysis/inventory.sql)

## Access and reporting

I set permissions by employee responsibility. Four Power BI dashboards compared sales and distributor performance with targets and prior periods. I used SQL and Excel to reconcile source records and flag about 20 dispatch, delivery and payment discrepancies each month.

## What the simulation demonstrates

The public example uses 48 fictional products and 3,778 simulated orders. All 576 monthly stock balances reconcile, yet only 76.2% of requested units shipped. A balanced ledger alone cannot tell a manager whether customers received what they ordered.

## Reconcile each product

For every SKU and month, opening quantity plus receipts minus dispatches must equal closing stock. The example tracks 48 products across 12 months. Checking each row avoids offsetting errors between products.

## Separate demand from dispatch

The simulated ledger limits dispatches to available stock. It can therefore balance perfectly while only shipping part of a request. The unit fill rate measures this shortfall separately.

## What should the operator review?

Choose a measure from the full synthetic ledger.

| Measure | Simulated demand · units |
| --- | ---: |
| Requested | 96,087 |
| Shipped | 73,219 |
| Unfilled | 22,868 |

### Demand

**96,087 requested**

A large order can matter more to stock planning than several small ones. Summing requested units retains this distinction.

> 3,778 orders · 48 SKUs

### Dispatch

**73,219 shipped**

The ratio measures units dispatched across the entire sample. Averaging the percentages for individual orders would give small requests too much influence.

> 73,219 ÷ 96,087 = 76.20%

### Shortfall

**22,868 units**

This is unfilled demand in the example. It cannot establish lost revenue because the data do not show later substitutions or backorders.

> 96,087 − 73,219

## Next check

I would sort SKUs by unfilled quantity and compare their receipt dates with the first shortage in each month.

## Evidence and scope

The system and 23,000+ sales records describe my work at Sri Harsha. All dashboard orders, stock balances and fulfillment figures come from a separate synthetic dataset.

[All projects](../README.md)
