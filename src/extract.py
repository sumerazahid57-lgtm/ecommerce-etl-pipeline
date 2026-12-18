from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"


def extract_customers():
    return pd.read_csv(RAW_DATA_DIR / "customers.csv")


def extract_products():
    return pd.read_csv(RAW_DATA_DIR / "products.csv")


def extract_orders():
    return pd.read_csv(RAW_DATA_DIR / "orders.csv")


def extract_all():
    customers = extract_customers()
    products = extract_products()
    orders = extract_orders()

    return customers, products, orders


if __name__ == "__main__":
    customers, products, orders = extract_all()

    print("CUSTOMERS:", len(customers))
    print("PRODUCTS:", len(products))
    print("ORDERS:", len(orders))
    print("Extraction completed successfully.")
