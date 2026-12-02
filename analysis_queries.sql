-- Run these queries against the sales table created by src/analyze_sales.py.
-- 1. Revenue by product
SELECT product, SUM(quantity * unit_price) AS revenue
FROM sales GROUP BY product ORDER BY revenue DESC;

-- 2. Revenue by region
SELECT region, SUM(quantity * unit_price) AS revenue
FROM sales GROUP BY region ORDER BY revenue DESC;

-- 3. Monthly revenue
SELECT substr(order_date, 1, 7) AS month,
       SUM(quantity * unit_price) AS revenue
FROM sales GROUP BY month ORDER BY month;

-- 4. Best-selling products by units
SELECT product, SUM(quantity) AS units_sold
FROM sales GROUP BY product ORDER BY units_sold DESC;
