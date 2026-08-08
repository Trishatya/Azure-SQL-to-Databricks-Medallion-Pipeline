-- =====================================================
-- Silver Layer Tables
-- =====================================================

CREATE TABLE IF NOT EXISTS silver.product (
    ProductID INT,
    Name STRING,
    StandardCost DECIMAL(18,2),
    ModifiedDate TIMESTAMP,
    load_date TIMESTAMP
)
USING DELTA;

CREATE TABLE IF NOT EXISTS silver.sales (
    salesOrderID INT,
    orderDate TIMESTAMP,
    customerID INT,
    orderValue DECIMAL(18,2),
    ModifiedDate TIMESTAMP,
    load_date TIMESTAMP
)
USING DELTA;

CREATE TABLE IF NOT EXISTS silver.customer (
    customerID INT,
    Title STRING,
    FirstName STRING,
    MiddleName STRING,
    LastName STRING,
    CompanyName STRING,
    EmailAddress STRING,
    Phone STRING,
    ModifiedDate TIMESTAMP,
    load_date TIMESTAMP,
    start_date TIMESTAMP,
    end_date TIMESTAMP,
    is_active STRING
)
USING DELTA;