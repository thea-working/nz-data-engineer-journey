from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import col, when


def main():
    spark = (
        SparkSession.builder
        .appName("dataframe_filtering")
        .master("local[*]")
        .getOrCreate()
    )

    orders = [
        (1, 101, "completed", 120.0),
        (2, 102, "pending", 80.0),
        (3, 101, "completed", 200.0),
        (4, 103, "cancelled", 50.0),
        (5, 102, "completed", 150.0)
    ]
    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("status", StringType(), True),
        StructField("amount", DoubleType(), True)
    ])

    orders_df = spark.createDataFrame(orders, orders_schema)

    cleaned_orders = (
        orders_df
        .filter((col("status") == "completed")
                & (col("amount") > 0)
                )
        .withColumn(
            "order_level",
            when(col("amount") >= 150, "high")
            .otherwise("normal")
        )
        .select("order_id", "customer_id", "amount", "order_level")
        .orderBy(col("amount").desc(), col("order_id").asc())
    )

    cleaned_orders.show()


if __name__ == "__main__":
    main()
