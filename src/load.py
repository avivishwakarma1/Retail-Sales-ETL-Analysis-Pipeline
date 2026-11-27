from pathlib import Path
import sqlite3

BASE = Path(__file__).resolve().parent.parent
OUTPUT = BASE / "data" / "processed"
DB_PATH = OUTPUT / "retail_sales.db"

def load_data(sales_df):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    pandas_df = sales_df.toPandas()

    with sqlite3.connect(DB_PATH) as connection:
        pandas_df.to_sql(
            "sales", connection,
            if_exists="replace", index=False
        )

    print(f"Loaded {len(pandas_df)} records into {DB_PATH}")
