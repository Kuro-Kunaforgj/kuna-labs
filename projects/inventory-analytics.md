# Inventory and fulfillment

Sri Harsha Enterprises · synthetic demonstration · SQL · Excel · Power BI

**76.2% unit fill rate in simulation**

## Can inventory balance even when customer demand goes unmet?

My reporting work covered stock, suppliers, distribution and order fulfillment. I reconstructed these relationships using 48 fictional SKUs and 3,778 orders.

## Result

All 576 monthly stock balances reconcile. The example still has a shortfall of 22,868 units across the year.

[Read the runnable example](../analysis/inventory.sql)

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

Deterministic inventory simulation rerun from the portfolio code. All figures are fictional and separate from employer results.

[All projects](../README.md)
