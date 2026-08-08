from pyspark.sql.functions import *
from datetime import datetime

# =====================================================
# Incremental Load - SCD Type 1
# =====================================================

# Create widget to capture batch ID
dbutils.widgets.text("batch_id", "")
batch_id = dbutils.widgets.get("batch_id")

# =====================================================
# Read Metadata
# =====================================================

master_tbl_df = spark.sql(f"""
SELECT *
FROM metadata.master_tble
WHERE batch_id = '{batch_id}'
""")

display(master_tbl_df)

row = master_tbl_df.first()

src_tbl_name_dynamic = row["source_tbl_name"]
bronze_tbl_name_dynamic = row["bronze_tbl_name"]
silver_tbl_name_dynamic = row["silver_tbl_name"]
data_load_strategy_dynamic = row["data_load_strategy"]
prev_modified_date_dynamic = row["watermark_column"]

print("Source Table      :", src_tbl_name_dynamic)
print("Bronze Table      :", bronze_tbl_name_dynamic)
print("Silver Table      :", silver_tbl_name_dynamic)
print("Load Strategy     :", data_load_strategy_dynamic)
print("Previous Watermark:", prev_modified_date_dynamic)

# =====================================================
# Azure SQL JDBC Connection
# =====================================================

src_url = (
    "jdbc:sqlserver://kiittestdbserver1.database.windows.net:1433;"
    "database=sales_db;"
    "user=kiituser;"
    "password=kiit#1234;"
)

# =====================================================
# Convert Watermark Format
# =====================================================

try:
    dt = datetime.strptime(
        str(prev_modified_date_dynamic),
        "%Y-%m-%d %H:%M:%S.%f"
    )

    formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

except ValueError:
    raise ValueError("Invalid Watermark Format")

# =====================================================
# Read Incremental Records
# =====================================================

filter_condition = f"ModifiedDate > '{formatted_date}'"

source_df = (
    spark.read.format("jdbc")
        .option("url", src_url)
        .option(
            "dbtable",
            f"(SELECT * FROM {src_tbl_name_dynamic} WHERE {filter_condition}) AS temp"
        )
        .load()
)

display(source_df)

# =====================================================
# Calculate New Watermark
# =====================================================

src_max_modified_date = source_df.agg(
    max("ModifiedDate")
).first()[0]

print("New Watermark :", src_max_modified_date)

# =====================================================
# Apply SCD Type 1
# =====================================================

if src_max_modified_date is None:

    print("No new data to process")

elif data_load_strategy_dynamic == "DeltaLoad_SCD1":

    # Remove Duplicate Records
    source_df_add_col = (
        source_df
        .dropDuplicates()
        .withColumn("load_date", current_timestamp())
    )

    # Write Bronze Layer
    source_df_add_col.write.mode("overwrite") \
        .saveAsTable(bronze_tbl_name_dynamic)

    # Merge into Silver Layer
    silver_query = f"""
    MERGE INTO {silver_tbl_name_dynamic} AS target
    USING {bronze_tbl_name_dynamic} AS source
    ON source.salesOrderID = target.salesOrderID

    WHEN MATCHED THEN
        UPDATE SET *

    WHEN NOT MATCHED THEN
        INSERT *
    """

    spark.sql(silver_query)

    # Update Watermark
    spark.sql(f"""
        UPDATE metadata.master_tble
        SET watermark_column = '{src_max_modified_date}'
        WHERE batch_id = '{batch_id}'
    """)

else:

    print("Unsupported Strategy :", data_load_strategy_dynamic)