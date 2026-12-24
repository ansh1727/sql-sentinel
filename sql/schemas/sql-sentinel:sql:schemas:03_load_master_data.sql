USE sql_sentinel;

SHOW VARIABLES LIKE 'local_infile';

LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/master/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(customer_id, customer_name, email, phone, city,
state, registration_date, customer_segment, @active)
SET is_active = CASE LOWER(TRIM(@active))
    WHEN 'true' THEN 1
    WHEN 'false' THEN 0
    ELSE NULL
END;

SHOW WARNINGS;
SELECT COUNT(*) FROM customers;


SELECT is_active, COUNT(*)
FROM customers
GROUP BY is_active;



LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/master/suppliers.csv'
INTO TABLE suppliers
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(supplier_id, supplier_name, email, phone, city,
 state, supplier_rating, onboarding_date, @active)
SET is_active = CASE LOWER(@active)
    WHEN 'true' THEN 1 WHEN 'false' THEN 0 ELSE NULL END;
    

SHOW WARNINGS;
SELECT COUNT(*) FROM suppliers;


LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/master/departments.csv'
INTO TABLE departments
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(department_id, department_name, location,
 created_date, @active)
SET is_active = CASE LOWER(@active)
    WHEN 'true' THEN 1 WHEN 'false' THEN 0 ELSE NULL END;
    
    
SHOW WARNINGS;
SELECT COUNT(*) FROM departments;



LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/master/products.csv'
INTO TABLE products
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(product_id, sku, product_name, category, sub_category,
 cost_price, selling_price, supplier_id, created_date, @active)
SET is_active = CASE LOWER(@active)
    WHEN 'true' THEN 1 WHEN 'false' THEN 0 ELSE NULL END;
    
    
SHOW WARNINGS;
SELECT COUNT(*) FROM products;


LOAD DATA LOCAL INFILE
'/Users/anshpathak/Desktop/sql-sentinel/data/raw/master/employees.csv'
INTO TABLE employees
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(employee_id, employee_name, email, department_id,
 job_role, hire_date, salary, @active)
SET is_active = CASE LOWER(@active)
    WHEN 'true' THEN 1 WHEN 'false' THEN 0 ELSE NULL END;
    
SHOW WARNINGS;
SELECT COUNT(*) FROM employees;



SELECT 'customers' AS dataset, COUNT(*) AS records FROM customers
UNION ALL
SELECT 'suppliers', COUNT(*) FROM suppliers
UNION ALL
SELECT 'departments', COUNT(*) FROM departments
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'employees', COUNT(*) FROM employees;




SELECT * FROM customers LIMIT 5;
SELECT * FROM suppliers LIMIT 5;
SELECT * FROM departments LIMIT 5;
SELECT * FROM products LIMIT 5;
SELECT * FROM employees LIMIT 5;



SELECT is_active, COUNT(*)
FROM customers
GROUP BY is_active;