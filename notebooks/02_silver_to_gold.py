# Databricks notebook source
# Part 3 — silver -> gold: business aggregates for the dashboard. Run 00_setup first.
from pyspark.sql import functions as F

silver = spark.read.format("delta").load(f"{lake_silver}/orders")

gold = (
    silver.groupBy("order_date", "category")
    .agg(
        F.sum("amount").alias("revenue"),
        F.countDistinct("order_id").alias("orders"),
        F.countDistinct("customer_id").alias("customers"),
    )
)

gold_path = f"{lake_gold}/daily_revenue"

# gold is fully recomputed from silver -> overwrite is safe & idempotent
(
    gold.write.format("delta")
    .mode("overwrite")
    .save(gold_path)
)

# compact small files so Power BI reads fast
spark.sql(f"OPTIMIZE delta.`{gold_path}`")

display(spark.read.format("delta").load(gold_path).orderBy(F.desc("order_date")).limit(10))
