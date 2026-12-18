def validate_customers(customers):
    errors = []

    if customers["customer_id"].duplicated().any():
        errors.append("Duplicate customer IDs found.")

    if customers["customer_name"].isna().any():
        errors.append("Missing customer names found.")

    if customers["email"].isna().any():
        errors.append("Missing customer emails found.")

    return errors


def validate_products(products):
    errors = []

    if products["product_id"].duplicated().any():
        errors.append("Duplicate product IDs found.")

    if products["product_name"].isna().any():
        errors.append("Missing product names found.")

    if products["unit_price"].isna().any():
        errors.append("Missing or invalid product prices found.")
    elif (products["unit_price"] <= 0).any():
        errors.append("Non-positive product prices found.")

    return errors


def validate_orders(orders, customers, products):
    errors = []

    if orders["order_id"].duplicated().any():
        errors.append("Duplicate order IDs found.")

    if orders["quantity"].isna().any():
        errors.append("Missing or invalid order quantities found.")
    elif (orders["quantity"] <= 0).any():
        errors.append("Non-positive order quantities found.")

    if orders["order_date"].isna().any():
        errors.append("Missing or invalid order dates found.")

    invalid_customers = orders[
        ~orders["customer_id"].isin(customers["customer_id"])
    ]

    if not invalid_customers.empty:
        errors.append("Orders reference customers that do not exist.")

    invalid_products = orders[
        ~orders["product_id"].isin(products["product_id"])
    ]

    if not invalid_products.empty:
        errors.append("Orders reference products that do not exist.")

    return errors


def validate_all(customers, products, orders):
    errors = []

    errors.extend(validate_customers(customers))
    errors.extend(validate_products(products))
    errors.extend(validate_orders(orders, customers, products))

    return errors
