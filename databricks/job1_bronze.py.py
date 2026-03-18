# job1_bronze.py

from pyspark.sql.functions import col
from datetime import datetime

# -----------------------------
# 1. Read Data from S3
# -----------------------------
df = spark.read \
    .option("ignoreCorruptFiles", "true") \
    .parquet("s3://deproject1datalake/raw/batch/")

# -----------------------------
# 2. Standardize Column Names
# -----------------------------
df = df.toDF(*[c.lower() for c in df.columns])

# -----------------------------
# 3. Basic Validation
# -----------------------------
if df.count() == 0:
    raise Exception("No data found in raw dataset")

# -----------------------------
# 4. Detect Columns Dynamically
# -----------------------------
cols = df.columns

distance_col = None
fare_col = None

if "trip_distance" in cols:
    distance_col = "trip_distance"
elif "trip_miles" in cols:
    distance_col = "trip_miles"

if "fare_amount" in cols:
    fare_col = "fare_amount"
elif "driver_pay" in cols:
    fare_col = "driver_pay"
elif "sales_tax" in cols:
    fare_col = "sales_tax"

# Rename columns
if distance_col:
    df = df.withColumnRenamed(distance_col, "trip_distance")

if fare_col:
    df = df.withColumnRenamed(fare_col, "fare_amount")

# -----------------------------
# 5. Data Cleaning
# -----------------------------
df_clean = df.filter(col("trip_distance") > 0) \
             .filter(col("fare_amount") > 0) \
             .dropna()

# -----------------------------
# 6. Schema Handling
# -----------------------------
existing_df = spark.table("bronze_taxi")
existing_schema = existing_df.schema

for field in existing_schema:
    if field.name in df_clean.columns:
        df_clean = df_clean.withColumn(
            field.name,
            col(field.name).cast(field.dataType)
        )

# -----------------------------
# 7. Write to Delta (Bronze)
# -----------------------------
df_clean.write \
    .format("delta") \
    .mode("append") \
    .option("mergeSchema", "true") \
    .saveAsTable("bronze_taxi")

# -----------------------------
# 8. Logging
# -----------------------------
print("Pipeline run time:", datetime.now())