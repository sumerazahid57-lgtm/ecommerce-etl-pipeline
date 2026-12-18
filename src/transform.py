import pandas as pd


def transform_customers(customers):
    customers = customers.copy()

    customers["customer_name"] = customers["customer_name"].str.strip()
    customers["email"] = customers["email"].str.strip().str.lower()
    customers["city"] = customers["city"].str.strip()

    customers["email"] = customers["email"].replace("", pd.NA)

    return customers


def transform_products(products):
    products = products.copy()

    products["product_name"] = products["product_name"].str.strip()
    products["category"] = products["category"].str.strip()

    products["unit_price"] = pd.to_numeric(
        products["unit_price"], errors="coerce"
    )

    return products


def transform_orders(orders):
    orders = orders.copy()

    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    orders["quantity"] = pd.to_numeric(
        orders["quantity"], errors="coerce"
    )

    return orders


def transform_all(customers, products, orders):
    customers = transform_customers(customers)
    products = transform_products(products)
    orders = transform_orders(orders)

    return customers, products, orders
