-- Customer table
CREATE TABLE customer (
    customerID INT PRIMARY KEY,
    Title NVARCHAR(50),
    FirstName NVARCHAR(100),
    MiddleName NVARCHAR(100),
    LastName NVARCHAR(100),
    CompanyName NVARCHAR(100),
    EmailAddress NVARCHAR(255),
    Phone NVARCHAR(50),
    ModifiedDate DATETIME
);

-- Product table
CREATE TABLE product (
    ProductID INT PRIMARY KEY,
    Name NVARCHAR(100),
    StandardCost DECIMAL(18, 2),
    ModifiedDate DATETIME
);

-- Sales table
CREATE TABLE sales (
    salesOrderID INT PRIMARY KEY,
    orderDate DATETIME ,
    customerID INT,
    orderValue DECIMAL(18, 2),
    ModifiedDate DATETIME
);

-- Junction table for sales items
CREATE TABLE sales_items (
    salesItemID INT PRIMARY KEY,
    salesOrderID INT ,
    ProductID INT,
    Quantity INT,
    LineTotal DECIMAL(18, 2)
);
