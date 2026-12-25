USE sql_sentinel;
SHOW INDEX FROM orders;
SHOW INDEX FROM products;


SELECT *
FROM customers
WHERE customer_id = 1000;


SELECT customer_id, customer_name, city
FROM customers
WHERE customer_id = 1000;



SELECT *
FROM orders
WHERE order_status = 'Delivered'
AND YEAR(order_date) = 2025;


SELECT *
FROM orders
WHERE order_status = 'Delivered'
AND order_date >= '2025-01-01'
AND order_date < '2026-01-01';



SELECT *
FROM products
WHERE category LIKE '%Electronics%';



SELECT *
FROM products
WHERE category = 'Electronics';



SELECT DISTINCT customer_id, customer_name
FROM customers;



SELECT customer_id, customer_name
FROM customers;



SELECT DISTINCT c.customer_id
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id;


SELECT c.customer_id
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);


SELECT COUNT(*)
FROM orders
WHERE order_status = 'Delivered'
AND YEAR(order_date) = 2025;



SELECT COUNT(*)
FROM orders
WHERE order_status = 'Delivered'
AND order_date >= '2025-01-01'
AND order_date < '2026-01-01';