from src.generate_data import generate_data
from src.extract import extract_data
from src.transform import create_spark_session, transform_data
from src.validate import validate_data
from src.load import load_data

def run_pipeline():
    print("\\n=== RETAIL SALES ETL PIPELINE ===")

    generate_data()
    orders, customers, products = extract_data()

    spark = create_spark_session()
    try:
        sales = transform_data(
            orders, customers, products, spark
        )
        sales.show(truncate=False)

        validate_data(sales)
        load_data(sales)

        print("ETL pipeline completed successfully!")
    finally:
        spark.stop()

if __name__ == "__main__":
    run_pipeline()
