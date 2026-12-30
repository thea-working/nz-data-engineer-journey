from pyspark.sql import SparkSession, Window
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import col, row_number, rank


def main():
    spark = (
        SparkSession.builder
        .appName("dataframe_filtering")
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

    aggregated_orders_df = (
        orders_df
        .withColumn(
            "row_num",
            row_number().over(
                Window.partitionBy("customer_id")
                .orderBy(col("order_date").desc())
            )
        )
        .filter(col("row_num") == 1)
        .drop("row_num")
    )

    aggregated_orders_df.show()

    orders = [
        (1, "Christchurch", 101, 120.0),
        (2, "Christchurch", 102, 300.0),
        (3, "Christchurch", 103, 200.0),
        (4, "Auckland", 104, 500.0),
        (5, "Auckland", 105, 350.0),
        (6, "Auckland", 106, 450.0),
        (7, "Wellington", 107, 180.0),
        (8, "Wellington", 108, 250.0),
        (9, "Wellington", 109, 100.0)
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("city", StringType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True)
    ])

    orders_df = spark.createDataFrame(orders, orders_schema)

    ranked_orders_df = (
        orders_df
        .withColumn(
            "rank",
            rank().over(
                Window.partitionBy("city")
                .orderBy(col("amount").desc(), col("order_id").asc())
            )
        )
        .filter(col("rank") <= 2)
        .select("city", "order_id", "customer_id", "amount", "rank")
    )

    ranked_orders_df.show()


if __name__ == "__main__":
    main()
