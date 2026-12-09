PRAGMA foreign_keys = ON;

-- 1. Customer Dimension
CREATE TABLE IF NOT EXISTS DIM_CUSTOMER (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT,
    segment TEXT
);

-- 2. Product Dimension
CREATE TABLE IF NOT EXISTS DIM_PRODUCT (
    product_id TEXT PRIMARY KEY,
    category TEXT,
    sub_category TEXT,
    product_name TEXT
);

-- 3. Date Dimension
CREATE TABLE IF NOT EXISTS DIM_DATE (
    date_key TEXT PRIMARY KEY,
    year INTEGER,
    quarter INTEGER,
    month INTEGER,
    month_name TEXT,
    day INTEGER
);

-- 4. Geography Dimension
CREATE TABLE IF NOT EXISTS DIM_GEOGRAPHY (
    geography_id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT,
    city TEXT,
    state TEXT,
    postal_code TEXT NOT NULL DEFAULT '',
    region TEXT,
    UNIQUE(country, city, state, postal_code, region)
);

-- 5. Sales Fact Table
CREATE TABLE IF NOT EXISTS FACT_SALES (
    row_id INTEGER PRIMARY KEY,
    order_id TEXT NOT NULL,
    order_date TEXT,
    ship_date TEXT,
    ship_mode TEXT,
    customer_id TEXT,
    product_id TEXT,
    geography_id INTEGER,
    sales REAL,
    quantity INTEGER,
    discount REAL,
    profit REAL,

    FOREIGN KEY (customer_id)
        REFERENCES DIM_CUSTOMER(customer_id),

    FOREIGN KEY (product_id)
        REFERENCES DIM_PRODUCT(product_id),

    FOREIGN KEY (order_date)
        REFERENCES DIM_DATE(date_key),

    FOREIGN KEY (ship_date)
        REFERENCES DIM_DATE(date_key),

    FOREIGN KEY (geography_id)
        REFERENCES DIM_GEOGRAPHY(geography_id)
);

-- Indexes for analysis
CREATE INDEX IF NOT EXISTS idx_sales_order
ON FACT_SALES(order_id);

CREATE INDEX IF NOT EXISTS idx_sales_customer
ON FACT_SALES(customer_id);

CREATE INDEX IF NOT EXISTS idx_sales_product
ON FACT_SALES(product_id);

CREATE INDEX IF NOT EXISTS idx_sales_date
ON FACT_SALES(order_date);
