# Sales warehouse queries

Course exercises · SQLite · ROLAP · SQL

**6 reporting perspectives**

## How do sales differ across time, product and geography?

I queried sales facts by quarter, region, quarter and region, quarter and state, customer and category. I also used correlated subqueries and CSV exports.

## Result

Related exercises included column profiling, dependency checks and MongoDB document operations. The work used classroom datasets.

## Moving between reporting levels

A quarterly total can conceal different regional trends. I grouped sales facts by time and geography, then combined those dimensions to compare regions within each quarter. I calculated sales value from units times unit price rather than adding unit prices alone.

## SQL questions

A nested query finds the highest total sales across products. A correlated subquery compares the quantity on each line with that product’s average. I also compared customer counts by region against the average regional count and exported ordered results for spreadsheet review.

## Six views of the same sales activity

For a worked example, consider three synthetic lines. East sells two units at $10 in Q1 and one at $15 in Q2. West sells three at $10 in Q1. Switch the grouping to see which questions the totals can answer.

| Measure | Illustrative regional totals |
| --- | ---: |
| East | $35 |
| West | $30 |

### Quarter

**Q1 $50 · Q2 $15**

The time view combines all geographies. The first quarter includes two lines and five units. A change in the number of transactions can move total sales even when unit prices stay unchanged.

> GROUP BY quarter

### Region

**East $35 · West $30**

Combining both quarters makes East the larger region by value. In Q1 alone West leads. A report should always make the selected date range visible.

> GROUP BY region

### Quarter × region

**Q1 East $20 · West $30**

Q2 contains just the $15 East line. A missing West row could mean no activity or missing data. A calendar joined to a complete region list would make the difference visible.

> GROUP BY quarter, region

### Quarter × state

**Drill into geography**

State-level totals can explain where a region changed. The example lacks state codes, so producing this view requires a geography lookup keyed to each sale.

> GROUP BY quarter, state

### Customer

**Compare buying patterns**

Aggregate line values by customer before ordering the results. A separate count of distinct orders keeps large baskets from being mistaken for frequent purchases.

> GROUP BY customer_id

### Category

**Compare product mix**

Join products to their category using a unique product key. Check that the category totals still equal the ungrouped sales total before exporting.

> SUM(units × unit_price) grouped by category

## Next check

The first three views must each reconcile to $65. If a join changes that amount, I would check for repeated dimension keys or unmatched products before publishing the report.

## Evidence and scope

MIS 502 relational OLAP and subquery exercises. The $65 ledger is a teaching example created for this page.

[All projects](../README.md)
