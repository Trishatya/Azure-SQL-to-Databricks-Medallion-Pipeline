from pyspark.sql.functions import *

# ==========================================
# Get Batch ID
# ==========================================

dbutils.widgets.text("batch_id", "")
batch_id = dbutils.widgets.get("batch_id")

# ==========================================
# Read Metadata
# ==========================================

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

print("Source:", src_tbl_name_dynamic)
print("Bronze:", bronze_tbl_name_dynamic)
print("Silver:", silver_tbl_name_dynamic)
print("Strategy:", data_load_strategy_dynamic)
print("Prev Watermark:", prev_modified_date_dynamic)

# ==========================================
# JDBC Connection
# ==========================================

src_url = (
    "jdbc:sqlserver://kiittestdbserver1.database.windows.net:1433;"
    "database=sales_db;"
    "user=kiituser;"
    "password=kiit#1234;"
)

# ==========================================
# Full Load
# ==========================================

if data_load_strategy_dynamic == "FullLoad":

    source_df = (
        spark.read.format("jdbc")
        .option("url", src_url)
        .option("dbtable", src_tbl_name_dynamic)
        .load()
    )

    display(source_df)

    src_max_modified_date = source_df.agg(max("ModifiedDate")).first()[0]

    print("New Watermark:", src_max_modified_date)

    source_df = source_df.withColumn(
        "load_date",
        current_timestamp()
    )

    source_df.write.mode("overwrite").saveAsTable(bronze_tbl_name_dynamic)

    source_df.write.mode("overwrite").saveAsTable(silver_tbl_name_dynamic)

    spark.sql(f"""
        UPDATE metadata.master_tble
        SET watermark_column='{src_max_modified_date}'
        WHERE batch_id='{batch_id}'
    """)

else:

    print("Invalid Batch ID")