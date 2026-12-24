LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/transactions/orders.csv'
INTO TABLE orders
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES;

SHOW WARNINGS;
SELECT COUNT(*) FROM orders;


LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/transactions/order_items.csv'
INTO TABLE order_items
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES;


SHOW WARNINGS;
SELECT COUNT(*) FROM order_items;



LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/transactions/payments.csv'
INTO TABLE payments
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(payment_id, order_id, payment_date,
 payment_amount, payment_method, payment_status);
 
 
SHOW WARNINGS;
SELECT COUNT(*) FROM payments;



LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/transactions/refunds.csv'
INTO TABLE refunds
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES;


SHOW WARNINGS;
SELECT COUNT(*) FROM refunds;


LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/transactions/inventory.csv'
INTO TABLE inventory
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES;


SHOW WARNINGS;
SELECT COUNT(*) FROM inventory;


SELECT 'orders' AS dataset, COUNT(*) AS records FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'payments', COUNT(*) FROM payments
UNION ALL
SELECT 'refunds', COUNT(*) FROM refunds
UNION ALL
SELECT 'inventory', COUNT(*) FROM inventory;




SELECT
    (SELECT COUNT(*) FROM customers) +
    (SELECT COUNT(*) FROM suppliers) +
    (SELECT COUNT(*) FROM departments) +
    (SELECT COUNT(*) FROM products) +
    (SELECT COUNT(*) FROM employees) +
    (SELECT COUNT(*) FROM orders) +
    (SELECT COUNT(*) FROM order_items) +
    (SELECT COUNT(*) FROM payments) +
    (SELECT COUNT(*) FROM refunds) +
    (SELECT COUNT(*) FROM inventory)
    AS total_records;