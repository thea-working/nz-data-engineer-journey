from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import when, col


def main():
    spark = (
        SparkSession.builder
        .appName("dataframe_review")
        .master("local[*]")
        .getOrCreate()
    )

    orders = [
        (1, 101, 120.0, "completed"),
        (2, 102, 80.0, "pending"),
        (3, 103, 200.0, "completed"),
        (4, 104, 50.0, "cancelled"),
        (5, 105, 90.0, "completed"),
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True),
        StructField("status", StringType(), True)
    ])
    orders_df = spark.createDataFrame(orders, orders_schema)

    cleaned_orders = (
        orders_df
        .filter(orders_df.status == "completed")
        .withColumn(
            "order_level",
            when(col("amount") >= 100, "high")
            .otherwise("normal")
        )
        .select("order_id", "customer_id", "amount", "order_level")
        .orderBy("order_id")
    )

    cleaned_orders.show()

if __name__ == "__main__":
    main()
