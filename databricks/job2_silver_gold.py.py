# job2_silver_gold.py

from pyspark.sql.functions import col, to_date, sum, avg, count

# -----------------------------
# 1. Read Bronze Table
# -----------------------------
df = spark.table("bronze_taxi")

# -----------------------------
# 2. Cast Required Columns
# -----------------------------
df = df.withColumn("trip_distance", col("trip_distance").cast("double")) \
       .withColumn("fare_amount", col("fare_amount").cast("double"))

# -----------------------------
# 3. Basic Validation
# -----------------------------
if df.count() == 0:
    raise Exception("Bronze table is empty")

# -----------------------------
# 4. Create Silver Layer (Aggregations)
# -----------------------------
silver_df = df.groupBy(
    to_date("tpep_pickup_datetime").alias("pickup_date")
).agg(
    sum("fare_amount").alias("daily_revenue"),
    avg("trip_distance").alias("avg_trip_distance"),
    count("*").alias("trip_count")
)

# -----------------------------
# 5. Write Silver Table
# -----------------------------
silver_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver_taxi_analytics")

# -----------------------------
# 6. Create Gold Layer (Business Metrics)
# -----------------------------
gold_df = silver_df.groupBy("pickup_date").agg(
    sum("daily_revenue").alias("total_daily_revenue"),
    sum("trip_count").alias("total_trips"),
    avg("avg_trip_distance").alias("avg_distance")
)

# -----------------------------
# 7. Write Gold Table
# -----------------------------
gold_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("gold_taxi_metrics")

# -----------------------------
# 8. Logging
# -----------------------------
print("Silver and Gold tables created successfully")