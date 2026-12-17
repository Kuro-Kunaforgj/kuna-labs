# Global sales reconciliation

Academic team analysis · Tableau · Excel · Data quality

**830 orders · 51,317 units**

## Why do three plausible sales totals disagree?

I compared order-level amounts with 2,155 product lines across 21 countries. The dashboard adds integer cents before converting them to dollars.

## Result

The product lines total $1,355,891.79. Counting each order total once yields $1,354,458.59. The audit preserves the $1,433.20 gap for review.

## Identify the unit of analysis

An order can contain several products. The original export repeated the entire order amount on each line. Adding that column gave $4,279,907.45, so filtering to a single product could still count other products in its basket.

## Keep the right measure

The dashboard sums individual line amounts for product comparisons and counts distinct order IDs for orders. Five lines with invalid dates remain in the full total under Unknown date.

## Which total belongs on the report?

Choose a question to see what can safely be counted.

### Sales

**$1,355,891.79**

Line values are additive across products. Each product contributes only its own sales value to the filtered total.

> 135,589,179 cents ÷ 100

### Orders

**830 distinct IDs**

Two lines from one order contribute one order to the overall count. Adding category order counts would count a mixed basket twice.

> 2,155 lines ÷ 830 orders ≈ 2.60 lines per order

### Reconciliation

**$1,433.20 unresolved**

An order-by-order comparison would isolate the records responsible for the residual. The available totals alone cannot attribute it to freight, discounts or rounding.

> Line total − unique order total

## Next check

I would obtain the original order headers for the mismatched IDs before relying on this figure for accounting.

## Evidence and scope

Global Sales Tableau reconstruction, saved order audit and a fresh sum of the portfolio product lines.

[All projects](../README.md)
