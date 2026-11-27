from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"

def extract_data():
    orders = pd.read_csv(RAW / "orders.csv")
    customers = pd.read_csv(RAW / "customers.csv")
    products = pd.read_csv(RAW / "products.csv")

    print("Orders:", len(orders))
    print("Customers:", len(customers))
    print("Products:", len(products))

    return orders, customers, products
