# Databricks notebook source
# Part 3 — bronze -> silver: clean, dedupe, type, audit. Run 00_setup first.
from pyspark.sql import functions as F

# widget lets ADF pass the run date; defaults to today for manual runs
dbutils.widgets.text("run_date", "")
run_date = dbutils.widgets.get("run_date") or None

path = f"{lake_bronze}/orders/*/*/*/" if not run_date else (
    f"{lake_bronze}/orders/{run_date.replace('-', '/')}/"
)
df = spark.read.parquet(path)

silver = (
    df.dropDuplicates(["order_id"])                       # sources resend data
    .filter(F.col("order_id").isNotNull())                # no null keys
    .withColumn("order_ts", F.to_timestamp("order_date"))
    .withColumn("order_date", F.to_date("order_date"))
    .withColumn("amount", F.col("amount").cast("double"))
    .withColumn("quantity", F.col("quantity").cast("int"))
    .withColumn("_ingested_at", F.current_timestamp())    # audit column
)

(
    silver.write.format("delta")
    .mode("append")
    .partitionBy("order_date")
    .option("mergeSchema", "false")  # schema enforcement ON
    .save(f"{lake_silver}/orders")
)

print(f"silver rows written: {silver.count()}")
