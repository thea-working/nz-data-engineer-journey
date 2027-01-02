from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType
from pyspark.sql.functions import col


def main():
    spark = (
        SparkSession.builder
        .appName("customer_orders_join")
        .master("local[*]")
        .getOrCreate()
    )

    customers = [
        (101, "Alice", "Auckland"),
        (102, "Bob", "Christchurch"),
        (103, "Charlie", "Wellington"),
        (104, "David", "Hamilton")
    ]

    customers_schema = StructType([
        StructField("customer_id", IntegerType(), True),
        StructField("customer_name", StringType(), True),
        StructField("city", StringType(), True)
    ])

    customers_df = spark.createDataFrame(customers, customers_schema)

    orders = [
        (1, 101, 120.0, "completed"),
        (2, 102, 80.0, "pending"),
        (3, 101, 200.0, "completed"),
        (4, 105, 150.0, "completed"),
        (5, 103, 90.0, "cancelled")
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True),
        StructField("status", StringType(), True)
    ])

    orders_df = spark.createDataFrame(orders, orders_schema)

    joined_df = (
        orders_df.alias("orders")
        .join(
            customers_df.alias("customers"),
            col("orders.customer_id") == col("customers.customer_id"),
            "left"
        )
        .select(
            col("orders.order_id").alias("order_id"),
            col("orders.customer_id").alias("customer_id"),
            col("customers.customer_name").alias("customer_name"),
            col("customers.city").alias("city"),
            col("orders.amount").alias("amount"),
            col("orders.status").alias("status")
        )
    )

    joined_df.show()

    customers = [
        (101, "Alice"),
        (101, "Alice"),
        (102, "Bob"),
        (103, "Charlie"),
        (104, "David")
    ]

    customers_schema = StructType([
        StructField("customer_id", IntegerType(), True),
        StructField("customer_name", StringType(), True)
    ])

    customers_df = spark.createDataFrame(customers, customers_schema)

    addresses = [
        (101, "Auckland"),
        (101, "Wellington"),
        (102, "Christchurch"),
        (103, "Wellington"),
        (104, "Hamilton")
    ]

    addresses_schema = StructType([
        StructField("customer_id", IntegerType(), True),
        StructField("city", StringType(), True)
    ])

    addresses_df = spark.createDataFrame(addresses, addresses_schema)

    orders = [
        (1, 101, 120.0),
        (2, 102, 80.0),
        (3, 103, 200.0),
        (4, 105, 150.0)
    ]

    orders_schema = StructType([
        StructField("order_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True)
    ])

    orders_df = spark.createDataFrame(orders, orders_schema)

    customers_df = customers_df.dropDuplicates(["customer_id"])
    addresses_df = addresses_df.dropDuplicates(["customer_id"])

    detailed_orders_df = (
        orders_df.alias("orders")
        .join(
            addresses_df.alias("addresses"),
            col("orders.customer_id") == col("addresses.customer_id"),
            "left"
        )
        .join(
            customers_df.alias("customers"),
            col("orders.customer_id") == col("customers.customer_id"),
            "left"
        )
        .select(
            col("orders.order_id").alias("order_id"),
            col("orders.customer_id").alias("customer_id"),
            col("customers.customer_name").alias("customer_name"),
            col("addresses.city").alias("city"),
            col("orders.amount").alias("amount")
        )
    )

    detailed_orders_df.show()


if __name__ == "__main__":
    main()
