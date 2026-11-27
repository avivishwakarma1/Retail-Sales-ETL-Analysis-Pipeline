from pyspark.sql.functions import col

def validate_data(sales_df):
    total = sales_df.count()

    duplicates = (
        sales_df.groupBy("order_id")
        .count()
        .filter(col("count") > 1)
        .count()
    )

    required = [
        "order_id", "customer_id", "product_id",
        "order_date", "quantity", "price", "total_amount"
    ]

    missing_condition = None
    for name in required:
        condition = col(name).isNull()
        missing_condition = (
            condition if missing_condition is None
            else missing_condition | condition
        )

    missing = sales_df.filter(missing_condition).count()

    invalid = sales_df.filter(
        (col("quantity") <= 0) |
        (col("price") < 0) |
        (col("total_amount") < 0)
    ).count()

    print("Total records:", total)
    print("Duplicate order IDs:", duplicates)
    print("Records with missing values:", missing)
    print("Records with invalid values:", invalid)

    if duplicates or missing or invalid:
        raise ValueError("Data validation failed")

    print("Data validation successful!")
