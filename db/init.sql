CREATE TABLE IF NOT EXISTS inventory (
  id SERIAL PRIMARY KEY,
  sku VARCHAR(20),
  product_name TEXT,
  quantity INT,
  last_scanned TIMESTAMP,
  status VARCHAR(10)  -- IN or OUT
);

COPY inventory (sku, product_name, quantity, last_scanned, status)
FROM '/data/inventory_unified.csv'
DELIMITER ','
CSV HEADER;
