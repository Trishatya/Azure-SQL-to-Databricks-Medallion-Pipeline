# Azure SQL to Databricks Medallion Data Pipeline

A metadata-driven ETL pipeline built using Azure SQL Database, Azure Databricks, PySpark, and Delta Lake to implement the Medallion Architecture (Bronze, Silver, and Gold) for scalable sales analytics.

---

## Project Overview

This project demonstrates an end-to-end Data Engineering pipeline that extracts sales data from Azure SQL Database, processes it in Azure Databricks using PySpark, and stores it in Bronze, Silver, and Gold layers following the Medallion Architecture.

The pipeline supports:

- Full Load
- Incremental Loading
- Watermark-Based Processing
- Slowly Changing Dimension (SCD) Type 1
- Slowly Changing Dimension (SCD) Type 2
- Business-ready Gold Layer Views

---

# Architecture

```text
                Azure SQL Database
                        │
                        ▼
             Metadata Configuration
                        │
                        ▼
              Bronze Layer (Raw Data)
                        │
                        ▼
          Silver Layer (Cleaned Data)
                        │
                        ▼
        Gold Layer (Business Analytics)
                        │
                        ▼
         Customer Sales Summary View
```

---

# Tech Stack

| Technology | Purpose |
|------------|---------|
| Azure SQL Database | Source System |
| Azure Databricks | Data Processing |
| PySpark | ETL Development |
| SQL | Data Definition & Queries |
| Delta Lake | Storage Format |
| JDBC | Azure SQL Connectivity |

---

# Project Features

- Metadata-driven ETL Pipeline
- Azure SQL Database Integration
- Azure Databricks Processing
- Bronze-Silver-Gold Medallion Architecture
- Full Load Processing
- Incremental Data Loading
- Watermark-Based Data Ingestion
- Slowly Changing Dimension (SCD) Type 1
- Slowly Changing Dimension (SCD) Type 2
- Delta Lake MERGE Operations
- Gold Layer Customer Sales Summary

---

# Folder Structure

```text
Azure-SQL-to-Databricks-Medallion-Pipeline/
│
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_insert_sample_data.sql
│
├── databricks/
│   ├── 01_metadata_setup.sql
│   ├── 02_create_bronze_tables.sql
│   ├── 03_create_silver_tables.sql
│   └── 04_create_gold_view.sql
│
├── notebooks/
│   ├── 01_full_load.py
│   ├── 02_incremental_scd1.py
│   ├── 03_incremental_scd2.py
│   └── utils.py
│

---

# ETL Workflow

## Step 1: Data Extraction

- Read data from Azure SQL Database using JDBC.
- Extract Customer, Product, Sales, and Sales Items tables.

---

## Step 2: Metadata Processing

- Read metadata configuration.
- Identify source table.
- Identify target Bronze and Silver tables.
- Select the loading strategy.
- Retrieve the previous watermark.

---

## Step 3: Bronze Layer

- Load raw source data.
- Add audit column (`load_date`).
- Store raw data in Delta tables.

---

## Step 4: Silver Layer

- Clean and transform data.
- Apply Full Load or Incremental Load.
- Implement SCD Type 1 or SCD Type 2.
- Update metadata watermark.

---

## Step 5: Gold Layer

- Join customer and sales data.
- Generate customer sales summary.
- Create business-ready analytical view.

---

# Loading Strategies

## Full Load

- Loads the complete source table.
- Overwrites Bronze and Silver tables.
- Updates the latest watermark.

---

## Incremental Load

- Reads only newly modified records.
- Uses the previous watermark.
- Reduces processing time.

---

# Slowly Changing Dimension (SCD)

## SCD Type 1

- Updates existing records.
- Does not maintain historical versions.

---

## SCD Type 2

- Preserves historical data.
- Maintains `start_date`, `end_date`, and `is_active` columns.
- Tracks changes over time.

---

# Gold Layer Output

The project creates the following analytical view:

```text
gold.customer_sales_summary
```

The view provides:

- Customer Details
- Total Sales
- Last Order Date
- Active/Inactive Status

---

# Future Improvements

- Azure Data Factory Integration
- Azure Data Lake Storage Gen2
- Azure Key Vault
- Power BI Dashboard
- CI/CD Pipeline
- Automated Scheduling
- Unit Testing

---

# Author

Trisatya Das

M.Tech – Manufacturing Process & Systems

Aspiring Data Engineer | Azure | PySpark | SQL