from pyspark.sql.functions import *
from datetime import datetime

# ==========================================================
# Read Batch ID
# ==========================================================

def get_batch_id():

    dbutils.widgets.text("batch_id", "")

    return dbutils.widgets.get("batch_id")


# ==========================================================
# Read Metadata
# ==========================================================

def read_metadata(batch_id):

    master_tbl_df = spark.sql(f"""
        SELECT *
        FROM metadata.master_tble
        WHERE batch_id = '{batch_id}'
    """)

    row = master_tbl_df.first()

    return {
        "source_table": row["source_tbl_name"],
        "bronze_table": row["bronze_tbl_name"],
        "silver_table": row["silver_tbl_name"],
        "strategy": row["data_load_strategy"],
        "watermark": row["watermark_column"]
    }


# ==========================================================
# Azure SQL JDBC Connection
# ==========================================================

def get_jdbc_url():

    return (
        "jdbc:sqlserver://kiittestdbserver1.database.windows.net:1433;"
        "database=sales_db;"
        "user=kiituser;"
        "password=kiit#1234;"
    )


# ==========================================================
# Convert Watermark
# ==========================================================

def format_watermark(watermark):

    dt = datetime.strptime(
        str(watermark),
        "%Y-%m-%d %H:%M:%S.%f"
    )

    return dt.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


# ==========================================================
# Update Watermark
# ==========================================================

def update_watermark(batch_id, watermark):

    spark.sql(f"""
        UPDATE metadata.master_tble
        SET watermark_column = '{watermark}'
        WHERE batch_id = '{batch_id}'
    """)