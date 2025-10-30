#!/usr/bin/env python3
"""
Simple Spark test script.
Run with: uv run python notebooks/simple_spark_test.py
"""

from pyspark.sql import SparkSession
import time

def main():
    print("🚀 Creating Spark session...")

    spark = SparkSession.builder \
        .appName("SimpleSparkTest") \
        .master("spark://localhost:7077") \
        .config("spark.executor.memory", "512m") \
        .getOrCreate()

    print(f"✅ Connected to Spark {spark.version}")
    print(f"   Master: {spark.sparkContext.master}")
    print(f"   App ID: {spark.sparkContext.applicationId}")
    print(f"   Default parallelism: {spark.sparkContext.defaultParallelism}")

    print("\n📊 Creating test DataFrame...")

    # Create sample data
    data = [
        ("Alice", 25, "Engineering"),
        ("Bob", 30, "Marketing"),
        ("Charlie", 35, "Engineering"),
        ("Diana", 28, "Sales"),
        ("Eve", 32, "Engineering")
    ]
    columns = ["Name", "Age", "Department"]

    df = spark.createDataFrame(data, columns)

    print("\n📋 Original DataFrame:")
    df.show()

    print("\n🔍 Filtering: Age > 28")
    df_filtered = df.filter(df.Age > 28)
    df_filtered.show()

    print("\n📈 Group by Department:")
    df.groupBy("Department").count().show()

    print("\n📊 Statistics:")
    df.describe("Age").show()

    # Convert to Pandas
    print("\n🐼 Converting to Pandas DataFrame:")
    pandas_df = df.toPandas()
    print(pandas_df)
    print(f"\nPandas DataFrame shape: {pandas_df.shape}")

    # Show Spark UI link
    print(f"\n🌐 View Spark job details at: http://localhost:4040")
    print(f"   Cluster Master UI: http://localhost:8080")

    print("\n⏳ Keeping session alive for 10 seconds (check Spark UI)...")
    time.sleep(10)

    print("\n🛑 Stopping Spark session...")
    spark.stop()

    print("✅ Test completed successfully!")

if __name__ == "__main__":
    main()
