from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, date_format, round as spark_round

def create_spark_session():
    return (
        SparkSession.builder
        .appName("RetailSalesETL")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "2")
        .getOrCreate()
    )

def transform_data(orders, customers, products, spark):
    orders_df = spark.createDataFrame(orders)
    customers_df = spark.createDataFrame(customers)
    products_df = spark.createDataFrame(products)

    orders_df = (
        orders_df
        .withColumn("order_id", col("order_id").cast("integer"))
        .withColumn("customer_id", col("customer_id").cast("integer"))
        .withColumn("product_id", col("product_id").cast("integer"))
        .withColumn("quantity", col("quantity").cast("integer"))
        .withColumn("order_date", to_date(col("order_date")))
    )

    customers_df = customers_df.withColumn(
        "customer_id", col("customer_id").cast("integer")
    )

    products_df = (
        products_df
        .withColumn("product_id", col("product_id").cast("integer"))
        .withColumn("price", col("price").cast("double"))
    )

    sales = (
        orders_df
        .join(customers_df, "customer_id", "inner")
        .join(products_df, "product_id", "inner")
        .withColumn(
            "total_amount",
            spark_round(col("price") * col("quantity"), 2)
        )
        .withColumn(
            "order_month",
            date_format(col("order_date"), "yyyy-MM")
        )
    )

    return sales.select(
        "order_id", "order_date", "order_month",
        "customer_id", "customer_name", "city",
        "product_id", "product_name", "category",
        "price", "quantity", "total_amount"
    )
