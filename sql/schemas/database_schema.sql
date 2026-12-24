USE sql_sentinel;
CREATE TABLE IF NOT EXISTS customers (
    customer_id BIGINT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    city VARCHAR(50) NOT NULL,
    state VARCHAR(50) NOT NULL,
    registration_date DATE NOT NULL,
    customer_segment VARCHAR(20) NOT NULL
        CHECK (customer_segment IN ('Regular','Premium','VIP')),
    is_active BOOLEAN NOT NULL DEFAULT TRUE
        CHECK (is_active IN (0,1))
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id BIGINT PRIMARY KEY,
    supplier_name VARCHAR(150) NOT NULL,
    email VARCHAR(150) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    city VARCHAR(50) NOT NULL,
    state VARCHAR(50) NOT NULL,
    supplier_rating DECIMAL(2,1) NOT NULL
        CHECK (supplier_rating BETWEEN 1 AND 5),
    onboarding_date DATE NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
        CHECK (is_active IN (0,1))
) ENGINE=InnoDB;


CREATE TABLE IF NOT EXISTS departments (
    department_id BIGINT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(50) NOT NULL,
    created_date DATE NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
        CHECK (is_active IN (0,1))
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS products (
    product_id BIGINT PRIMARY KEY,
    sku VARCHAR(50) NOT NULL UNIQUE,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(50) NOT NULL,
    sub_category VARCHAR(50) NOT NULL,
    cost_price DECIMAL(12,2) NOT NULL
        CHECK (cost_price > 0),
    selling_price DECIMAL(12,2) NOT NULL,
    supplier_id BIGINT NOT NULL,
    created_date DATE NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
        CHECK (is_active IN (0,1)),

    CHECK (selling_price >= cost_price),
    FOREIGN KEY (supplier_id)
        REFERENCES suppliers(supplier_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS employees (
    employee_id BIGINT PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    department_id BIGINT NOT NULL,
    job_role VARCHAR(50) NOT NULL,
    hire_date DATE NOT NULL,
    salary DECIMAL(12,2) NOT NULL
        CHECK (salary > 0),
    is_active BOOLEAN NOT NULL DEFAULT TRUE
        CHECK (is_active IN (0,1)),

    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
) ENGINE=InnoDB;

SHOW TABLES;
DESC customers;
DESC suppliers;
DESC departments;
DESC products;
DESC employees;



SELECT table_name, COUNT(*) AS columns_count
FROM information_schema.columns
WHERE table_schema = 'sql_sentinel'
GROUP BY table_name;


SELECT table_name, column_name, referenced_table_name
FROM information_schema.key_column_usage
WHERE table_schema = 'sql_sentinel'
AND referenced_table_name IS NOT NULL;


SHOW CREATE TABLE products;



CREATE TABLE IF NOT EXISTS orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    order_date DATE NOT NULL,
    order_status VARCHAR(20) NOT NULL
        CHECK (order_status IN ('Pending','Confirmed',
        'Shipped','Delivered','Cancelled','Returned')),
    total_amount DECIMAL(12,2) NOT NULL
        CHECK (total_amount > 0),

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
) ENGINE=InnoDB;



CREATE TABLE IF NOT EXISTS order_items (
    order_item_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL,
    product_id BIGINT NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(12,2) NOT NULL
        CHECK (unit_price > 0),
    line_total DECIMAL(12,2) NOT NULL,

    CHECK (line_total = quantity * unit_price),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
) ENGINE=InnoDB;



CREATE TABLE IF NOT EXISTS payments (
    payment_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL,
    payment_date DATE NOT NULL,
    payment_amount DECIMAL(12,2) NOT NULL
        CHECK (payment_amount > 0),
    payment_method VARCHAR(20) NOT NULL
        CHECK (payment_method IN
        ('UPI','Card','Net Banking','Wallet')),
    payment_status VARCHAR(20) NOT NULL
        CHECK (payment_status IN
        ('Success','Failed','Pending')),

    FOREIGN KEY (order_id) REFERENCES orders(order_id)
) ENGINE=InnoDB;



ALTER TABLE payments
ADD COLUMN successful_order_id BIGINT
GENERATED ALWAYS AS (
    CASE WHEN payment_status = 'Success'
         THEN order_id ELSE NULL END
) STORED,
ADD UNIQUE INDEX uq_successful_order (successful_order_id);





CREATE TABLE IF NOT EXISTS refunds (
    refund_id BIGINT PRIMARY KEY,
    payment_id BIGINT NOT NULL UNIQUE,
    refund_date DATE NOT NULL,
    refund_amount DECIMAL(12,2) NOT NULL
        CHECK (refund_amount > 0),
    refund_status VARCHAR(20) NOT NULL
        CHECK (refund_status IN
        ('Success','Failed','Pending')),

    FOREIGN KEY (payment_id)
        REFERENCES payments(payment_id)
) ENGINE=InnoDB;



CREATE TABLE IF NOT EXISTS inventory (
    product_id BIGINT NOT NULL,
    location_id INT NOT NULL
        CHECK (location_id BETWEEN 1 AND 10),
    stock_quantity INT NOT NULL
        CHECK (stock_quantity >= 0),
    reorder_level INT NOT NULL
        CHECK (reorder_level >= 0),
    last_updated DATE NOT NULL,

    PRIMARY KEY (product_id, location_id),
    FOREIGN KEY (product_id)
        REFERENCES products(product_id)
) ENGINE=InnoDB;


SHOW TABLES;

SELECT COUNT(DISTINCT table_name) AS tables_count,
       COUNT(*) AS columns_count
FROM information_schema.columns
WHERE table_schema = 'sql_sentinel';

SHOW INDEX FROM payments;
SHOW INDEX FROM inventory;

