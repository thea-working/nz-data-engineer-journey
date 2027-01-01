from pyspark.sql import SparkSession, Window
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import count, sum as spark_sum, when, col, dense_rank


def main():
    spark = (
        SparkSession.builder
        .appName("groupby_window_combination")
        .master("local[*]")
        .getOrCreate()
    )

    orders = [
        (1, 101, "completed", 120.0, "2026-12-01"),
        (2, 101, "completed", 200.0, "2026-12-05"),
        (3, 102, "pending", 80.0, "2026-12-02"),
        (4, 102, "completed", 150.0, "2026-12-08"),
        (5, 103, "completed", 300.0, "2026-12-03"),
        (6, 103, "completed", 180.0, "2026-12-10"),
        (7, 101, "pending", 90.0, "2026-12-09")
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("status", StringType(), True),
        StructField("amount", DoubleType(), True),
        StructField("order_date", StringType(), True)
    ])

    orders_df = spark.createDataFrame(orders, orders_schema)

    customer_orders_df = (
        orders_df
        .groupBy("customer_id")
        .agg(
            count("order_id").alias("total_orders"),
            spark_sum(
                when(col("status") == "completed", 1)
                .otherwise(0)
            ).alias("completed_orders"),
            spark_sum(col("amount")).alias("total_amount")
        )
    )

    customer_orders_df.show()

    ordered_orders_df = (
        orders_df
        .groupBy("customer_id")
        .agg(
            spark_sum(
                when((col("status") == "completed"), col("amount"))
                .otherwise(0)
            ).alias("completed_amount")
        )
        .withColumn(
            "revenue_rank",
            dense_rank().over(
                Window.orderBy(col("completed_amount").desc())
            )
        )
        .filter(col("revenue_rank") <=  2)
    )

    ordered_orders_df.show()


if __name__ == "__main__":
    main()
