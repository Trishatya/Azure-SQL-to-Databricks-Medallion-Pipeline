-- =====================================================
-- Gold Layer View
-- =====================================================

CREATE OR REPLACE VIEW gold.customer_sales_summary AS

SELECT
    c.customerID,
    CONCAT(c.FirstName, ' ', c.LastName) AS full_name,
    c.Title,
    c.CompanyName,
    c.EmailAddress,
    c.Phone,
    COALESCE(SUM(s.orderValue),0) AS total_sales_value,
    COALESCE(MAX(s.orderDate),NULL) AS last_order_date,
    c.is_active

FROM silver.customer c

LEFT JOIN silver.sales s
ON c.customerID = s.customerID

WHERE s.orderDate IS NOT NULL

GROUP BY
    c.customerID,
    c.FirstName,
    c.LastName,
    c.Title,
    c.CompanyName,
    c.EmailAddress,
    c.Phone,
    c.is_active;