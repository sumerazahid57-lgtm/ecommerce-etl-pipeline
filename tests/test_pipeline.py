import unittest
import pandas as pd

from src.transform import (
    transform_customers,
    transform_products,
    transform_orders
)

from src.validate import validate_all


class TestEcommercePipeline(unittest.TestCase):

    def setUp(self):
        self.customers = pd.DataFrame({
            "customer_id": [1, 2],
            "customer_name": [" Ali Khan ", "Sara Ahmed"],
            "email": ["ALI@GMAIL.COM", None],
            "city": [" Islamabad ", "Lahore"]
        })

        self.products = pd.DataFrame({
            "product_id": [101, 102],
            "product_name": [" Laptop ", "Smartphone"],
            "category": [" Electronics ", "Electronics"],
            "unit_price": ["150000", "85000"]
        })

        self.orders = pd.DataFrame({
            "order_id": [1001, 1002],
            "customer_id": [1, 2],
            "product_id": [101, 102],
            "quantity": ["1", "2"],
            "order_date": ["2026-12-01", "2026-12-02"]
        })

    def test_customer_data_cleaning(self):
        result = transform_customers(self.customers)

        self.assertEqual(result.loc[0, "customer_name"], "Ali Khan")
        self.assertEqual(result.loc[0, "email"], "ali@gmail.com")
        self.assertEqual(result.loc[0, "city"], "Islamabad")

    def test_missing_email_is_preserved(self):
        result = transform_customers(self.customers)

        self.assertTrue(pd.isna(result.loc[1, "email"]))
        self.assertEqual(len(result), 2)

    def test_product_price_conversion(self):
        result = transform_products(self.products)

        self.assertEqual(result.loc[0, "unit_price"], 150000)
        self.assertEqual(result.loc[1, "unit_price"], 85000)

    def test_order_data_conversion(self):
        result = transform_orders(self.orders)

        self.assertTrue(
            pd.api.types.is_datetime64_any_dtype(result["order_date"])
        )

        self.assertEqual(result.loc[0, "quantity"], 1)

    def test_data_validation(self):
        customers = transform_customers(self.customers)
        products = transform_products(self.products)
        orders = transform_orders(self.orders)

        errors = validate_all(customers, products, orders)

        self.assertEqual(
            errors,
            ["Missing customer emails found."]
        )

    def test_duplicate_customer_ids(self):
        customers = transform_customers(self.customers)
        customers.loc[1, "customer_id"] = 1

        errors = validate_all(
            customers,
            transform_products(self.products),
            transform_orders(self.orders)
        )

        self.assertIn("Duplicate customer IDs found.", errors)

    def test_invalid_product_prices(self):
        products = self.products.copy()
        products.loc[0, "unit_price"] = "invalid"

        products = transform_products(products)

        self.assertIn(
            "Missing or invalid product prices found.",
            validate_all(
                transform_customers(self.customers),
                products,
                transform_orders(self.orders)
            )
        )

    def test_invalid_customer_reference(self):
        orders = self.orders.copy()
        orders.loc[0, "customer_id"] = 999

        errors = validate_all(
            transform_customers(self.customers),
            transform_products(self.products),
            transform_orders(orders)
        )

        self.assertIn(
            "Orders reference customers that do not exist.",
            errors
        )


if __name__ == "__main__":
    unittest.main()
