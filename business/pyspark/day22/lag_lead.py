from pyspark.sql import SparkSession, Window
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import col, lag, lead


def main():
    spark = (
        SparkSession.builder
        .appName("dataframe_filtering")
        .master("local[*]")
        .getOrCreate()
    )

    orders = [
        (1, 101, 120.0, "2026-12-01"),
        (2, 101, 200.0, "2026-12-05"),
        (3, 101, 150.0, "2026-12-09"),
        (4, 102, 80.0, "2026-12-02"),
        (5, 102, 180.0, "2026-12-06"),
        (6, 102, 250.0, "2026-12-10"),
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True),
        StructField("order_date", StringType(), True)
    ])

    orders_df = spark.createDataFrame(orders, orders_schema)

    diff_orders_df = (
        orders_df
        .withColumn(
            "previous_amount",
            lag("amount").over(
                Window.partitionBy("customer_id").orderBy(col("order_date"))
            )
        )
        .withColumn(
            "amount_diff",
            col("amount") - col("previous_amount")
        )
        .select("order_id", "customer_id", "order_date", "amount", "previous_amount", "amount_diff")
        .orderBy("customer_id", "order_date")
    )

    diff_orders_df.show()

    next_orders_df = (
        orders_df
        .withColumn(
            "next_amount",
            lead("amount").over(
                Window.partitionBy("customer_id").orderBy(col("order_date"))
            )
        )
        .withColumn(
            "next_amount_diff",
            col("next_amount") - col("amount")
        )
        .select("order_id", "customer_id", "order_date", "amount", "next_amount", "next_amount_diff")
        .orderBy("customer_id", "order_date")
    )

    next_orders_df.show()


if __name__ == "__main__":
    main()
