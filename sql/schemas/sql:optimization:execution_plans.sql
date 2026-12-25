USE sql_sentinel;

SELECT VERSION();


EXPLAIN
SELECT *
FROM orders
WHERE order_id = 1000;


EXPLAIN FORMAT=TRADITIONAL
SELECT *
FROM orders
WHERE order_id = 1000;



EXPLAIN FORMAT = TRADITIONAL
SELECT * FROM orders
WHERE customer_id = 1000;


EXPLAIN FORMAT = TRADITIONAL
SELECT * FROM orders
WHERE order_id BETWEEN 1000 AND 1100;


EXPLAIN FORMAT = TRADITIONAL
SELECT * FROM orders
WHERE total_amount > 5000;


EXPLAIN FORMAT = TRADITIONAL
SELECT * FROM orders
WHERE order_status = 'Delivered'
AND YEAR(order_date) = 2025;


EXPLAIN FORMAT = TRADITIONAL
SELECT * FROM orders
WHERE order_status = 'Delivered'
AND order_date >= '2025-01-01'
AND order_date < '2026-01-01';


EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_status = 'Delivered'
AND YEAR(order_date) = 2025;

# '-> Filter: ((orders.order_status = \'Delivered\') and (year(orders.order_date) = 2025))  (cost=50285 rows=49844) (actual time=1.12..171 rows=279392 loops=1)\n    -> Table scan on orders  (cost=50285 rows=498442) (actual time=1.11..114 rows=500000 loops=1)\n'



EXPLAIN ANALYZE
SELECT * FROM orders
WHERE order_status = 'Delivered'
AND order_date >= '2025-01-01'
AND order_date < '2026-01-01';


# '-> Filter: ((orders.order_status = \'Delivered\') and (orders.order_date >= DATE\'2025-01-01\') and (orders.order_date < DATE\'2026-01-01\'))  (cost=50285 rows=5537) (actual time=1.57..177 rows=279392 loops=1)\n    -> Table scan on orders  (cost=50285 rows=498442) (actual time=1.55..115 rows=500000 loops=1)\n'



EXPLAIN ANALYZE
SELECT c.customer_name, o.total_amount
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
WHERE c.customer_id = 1000;

# '-> Index lookup on o using customer_id (customer_id = 1000)  (cost=2.8 rows=8) (actual time=0.399..0.405 rows=8 loops=1)\n'

EXPLAIN ANALYZE
SELECT order_status, COUNT(*)
FROM orders
GROUP BY order_status;

# '-> Table scan on <temporary>  (actual time=222..222 rows=6 loops=1)\n    -> Aggregate using temporary table  (actual time=222..222 rows=6 loops=1)\n        -> Table scan on orders  (cost=50285 rows=498442) (actual time=0.539..89.1 rows=500000 loops=1)\n'

EXPLAIN ANALYZE
SELECT product_id, selling_price,
RANK() OVER(ORDER BY selling_price DESC)
FROM products;

# '-> Window aggregate: rank() OVER (ORDER BY products.selling_price desc )   (cost=0 rows=9910) (actual time=19.4..22.9 rows=10000 loops=1)\n    -> Sort: products.selling_price DESC  (cost=1015 rows=9910) (actual time=19.4..20.2 rows=10000 loops=1)\n        -> Table scan on products  (cost=1015 rows=9910) (actual time=0.37..7.2 rows=10000 loops=1)\n'


EXPLAIN FORMAT=JSON
SELECT * FROM orders
WHERE order_id = 1000;

# '{\n  \"query\": \"/* select#1 */ select \'1000\' AS `order_id`,\'15914\' AS `customer_id`,\'2025-09-24\' AS `order_date`,\'Delivered\' AS `order_status`,\'43973.40\' AS `total_amount` from `sql_sentinel`.`orders` where true\",\n  \"query_plan\": {\n    \"operation\": \"Rows fetched before execution\",\n    \"access_type\": \"rows_fetched_before_execution\",\n    \"estimated_rows\": 1.0,\n    \"estimated_total_cost\": 0.0,\n    \"estimated_first_row_cost\": 0.0\n  },\n  \"query_type\": \"select\",\n  \"json_schema_version\": \"2.0\"\n}'




