import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"

def generate_data():
    RAW.mkdir(parents=True, exist_ok=True)

    datasets = {
        "customers.csv": (
            ["customer_id", "customer_name", "city"],
            [
                [1, "Aarav Sharma", "Delhi"],
                [2, "Priya Singh", "Mumbai"],
                [3, "Rahul Verma", "Bangalore"],
                [4, "Ananya Gupta", "Pune"],
                [5, "Vikram Kumar", "Chandigarh"],
            ]
        ),
        "products.csv": (
            ["product_id", "product_name", "category", "price"],
            [
                [101, "Laptop", "Electronics", 55000],
                [102, "Mobile Phone", "Electronics", 25000],
                [103, "Office Chair", "Furniture", 7000],
                [104, "Desk", "Furniture", 12000],
                [105, "Headphones", "Accessories", 2000],
            ]
        ),
        "orders.csv": (
            ["order_id", "customer_id", "product_id", "order_date", "quantity"],
            [
                [1001, 1, 101, "2025-01-05", 1],
                [1002, 2, 102, "2025-01-10", 2],
                [1003, 3, 103, "2025-02-02", 1],
                [1004, 1, 105, "2025-02-15", 3],
                [1005, 4, 104, "2025-03-01", 1],
                [1006, 5, 102, "2025-03-12", 1],
                [1007, 2, 101, "2025-03-20", 1],
                [1008, 3, 105, "2025-04-05", 2],
                [1009, 4, 103, "2025-04-15", 2],
                [1010, 5, 104, "2025-05-01", 1],
                [1011, 1, 102, "2025-05-12", 1],
                [1012, 2, 105, "2025-05-20", 2],
            ]
        )
    }

    for filename, (headers, rows) in datasets.items():
        with open(RAW / filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)
        print(f"Created {filename}")

if __name__ == "__main__":
    generate_data()
