from sqlalchemy import text

from database import engine


def load_customers(customers, connection):
    customers.to_sql(
        name="customers",
        con=connection,
        schema="ecommerce",
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(customers)} customers.")


def load_products(products, connection):
    products.to_sql(
        name="products",
        con=connection,
        schema="ecommerce",
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(products)} products.")


def load_orders(orders, connection):
    orders.to_sql(
        name="orders",
        con=connection,
        schema="ecommerce",
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(orders)} orders.")


def load_all(customers, products, orders):
    with engine.begin() as connection:
        existing_counts = connection.execute(
            text("""
                SELECT
                    (SELECT COUNT(*) FROM ecommerce.customers),
                    (SELECT COUNT(*) FROM ecommerce.products),
                    (SELECT COUNT(*) FROM ecommerce.orders)
            """)
        ).one()

        if any(existing_counts):
            raise RuntimeError(
                "Target tables are not empty. Loading cancelled "
                "to prevent duplicate records."
            )

        load_customers(customers, connection)
        load_products(products, connection)
        load_orders(orders, connection)


if __name__ == "__main__":
    print("Load module is ready.")
