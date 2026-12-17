-- Synthetic teaching example. Run in a new SQLite database.
CREATE TABLE movement (
  sku TEXT NOT NULL,
  period TEXT NOT NULL,
  opening INTEGER NOT NULL CHECK(opening >= 0),
  received INTEGER NOT NULL CHECK(received >= 0),
  requested INTEGER NOT NULL CHECK(requested >= 0),
  dispatched INTEGER NOT NULL CHECK(dispatched BETWEEN 0 AND requested),
  counted INTEGER NOT NULL CHECK(counted >= 0),
  PRIMARY KEY (sku, period)
);
INSERT INTO movement VALUES
 ('A','2026-01',10,5,12,12,3),
 ('B','2026-01',8,2,16,10,0),
 ('C','2026-01',20,0,5,5,14);
CREATE VIEW stock_review AS
SELECT sku, period, requested - dispatched AS unfilled_units,
       counted - (opening + received - dispatched) AS variance,
       ROUND(100.0 * dispatched / NULLIF(requested, 0), 2) AS unit_fill_pct
FROM movement;
SELECT * FROM stock_review ORDER BY sku;
