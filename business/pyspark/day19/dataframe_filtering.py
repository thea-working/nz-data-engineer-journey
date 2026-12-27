from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import col, when, count, sum as spark_sum


def main():
    spark = (
        SparkSession.builder
        .appName("dataframe_filtering")
        .master("local[*]")
        .getOrCreate()
    )

    orders = [
        (1, 101, 120.0, "completed", "Beijing"),
        (2, 102, 80.0, "pending", "Shanghai"),
        (3, 103, 200.0, "completed", "Shenzhen"),
        (4, 104, 50.0, "cancelled", "Beijing"),
        (5, 105, 90.0, "completed", None),
        (6, 106, None, "completed", "Shanghai"),
        (7, 107, 150.0, "completed", "Beijing"),
        (8, 108, 60.0, None, "Shenzhen"),
        (9, 109, 180.0, "completed", "Shanghai"),
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True),
        StructField("status", StringType(), True),
        StructField("city", StringType(), True)
    ])
    orders_df = spark.createDataFrame(orders, orders_schema)

    filtered_orders_df = (
        orders_df
        .filter((col("status") == "completed")
                & (col("amount") >= 100)
                & (col("city").isNotNull())
                )
        .orderBy("order_id")
    )

    filtered_orders_df.show()

    orders = [
        (1, 101, 120.0, "completed", "Beijing"),
        (2, 102, 80.0, "pending", "Shanghai"),
        (3, 103, 200.0, "completed", "Shenzhen"),
        (4, 104, 50.0, "cancelled", "Beijing"),
        (5, 105, 90.0, "completed", "Shanghai"),
        (6, 106, 150.0, "completed", "Beijing"),
        (7, 107, 70.0, "pending", "Shenzhen"),
        (8, 108, 180.0, "completed", "Shanghai"),
    ]

    orders_df = spark.createDataFrame(orders, orders_schema)
    agg_orders_df = (
        orders_df
        .filter(col("status") == "completed")
        .withColumn(
            "order_level",
            when(col("amount") >= 150, "high")
            .otherwise("normal")
        )
        .groupBy("city")
        .agg(
            count("order_id").alias("total_orders"),
            spark_sum("amount").alias("total_sales"),
            spark_sum(
                when(col("order_level") == "high", 1)
                .otherwise(0)
            ).alias("high_value_orders")
        )
        .orderBy(col("total_sales").desc(), col("city").asc())
    )

    agg_orders_df.show()


if __name__ == "__main__":
    main()
