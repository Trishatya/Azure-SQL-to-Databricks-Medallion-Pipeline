-- =====================================================
-- Create Databases
-- =====================================================

CREATE DATABASE IF NOT EXISTS metadata;
CREATE DATABASE IF NOT EXISTS bronze;
CREATE DATABASE IF NOT EXISTS silver;
CREATE DATABASE IF NOT EXISTS gold;

-- =====================================================
-- Drop Metadata Table (Optional)
-- =====================================================

DROP TABLE IF EXISTS metadata.master_tble;

-- =====================================================
-- Create Metadata Table
-- =====================================================

CREATE TABLE IF NOT EXISTS metadata.master_tble (
    batch_id STRING,
    source_name STRING,
    data_load_strategy STRING,
    source_tbl_name STRING,
    bronze_tbl_name STRING,
    silver_tbl_name STRING,
    watermark_column TIMESTAMP
)
USING DELTA;

-- =====================================================
-- Insert Metadata Records
-- =====================================================

INSERT OVERWRITE TABLE metadata.master_tble
VALUES
('100', 'azure_sql', 'FullLoad', 'dbo.product', 'bronze.product', 'silver.product', '2000-09-07 15:23:08.535000'),

('101', 'azure_sql', 'DeltaLoad_SCD1', 'dbo.sales', 'bronze.sales', 'silver.sales', '2000-09-07 15:23:08.535000'),

('102', 'azure_sql', 'DeltaLoad_SCD2', 'dbo.customer', 'bronze.customer', 'silver.customer', '2000-09-07 15:23:08.535000');