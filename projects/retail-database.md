# Retail database

Course exercise · SQLite · Joins · Composite keys

**9 tables**

## How can inventory be traced from shipments to orders?

I worked with a retail schema and wrote queries for inventory valuation, stock levels and shipment totals.

## Result

The script loaded 93 sample rows with eight foreign key relationships and zero foreign key violations in the sample.

## Following one inventory item

A product description belongs to an item. Stock and price belong to a particular size and color combination. The exercise connects customers, orders, products and inbound shipments using eight foreign key relationships. Composite keys identify order lines and shipment lines.

## From schema to report

For stock valuation I multiplied quantity on hand by the inventory price. For shipment valuation I joined each shipment line to inventory and summed price times received quantity. Grouping by order and filtering with HAVING also identified orders with multiple lines.

## From inventory records to a stock valuation

I reran the supplied SQLite script and checked the loaded rows. Select a report to see how the unit of analysis changes and which operation produces the result.

| Measure | Stock value by incoming shipment |
| --- | ---: |
| Shipment 1 | 12,999.5 |
| Shipment 2 | 6,499.75 |
| Shipment 3 | 17,970 |
| Shipment 4 | 11,990 |
| Shipment 5 | 50,987.5 |

### Stock on hand

**3,143 units**

Seven items expand into 32 inventory records across size and color variants. Multiplying price by quantity at that level produces a total stock value of 126,224.29. Joining order lines first could repeat a variant and inflate its value.

> SELECT SUM(inv_QOH * inv_item_price) FROM Inventory

### Order lines

**4 multi-line orders**

Six orders contain ten lines. Orders 1, 3, 5 and 6 contain two lines each. Order 4 has one line and two units, which illustrates why line count and quantity answer different questions.

> GROUP BY od_o_id HAVING COUNT(*) > 1

### Incoming stock

**11 shipment lines**

Five shipments have line values of 12,999.50, 6,499.75, 17,970.00, 11,990.00 and 50,987.50. The calculation uses the linked inventory price, so it estimates value at that price rather than a historical invoice cost.

> SUM(sl_quantity × inv_item_price) grouped by ship_id

### Integrity

**0 violations**

I checked the sample after loading the related tables. A clean result means the stored references resolve. Additional checks would still be needed for negative quantities and duplicate business records.

> PRAGMA foreign_key_check

## Next check

Before connecting a BI report, I would reconcile each summary with its own source table. Joining shipments and orders on inventory ID alone can multiply rows on both sides.

## Evidence and scope

TKUNA.sql rerun in a fresh SQLite database. Only aggregates are shown. Values use the sample price units.

[All projects](../README.md)
