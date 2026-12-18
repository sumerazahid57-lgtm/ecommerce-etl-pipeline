from extract import extract_all
from transform import transform_all
from validate import validate_all
from load import load_all
from logger import logger


def main():
    logger.info("Starting E-Commerce ETL Pipeline")

    try:
        customers, products, orders = extract_all()

        logger.info(
            "Extraction completed: %s customers, %s products, %s orders",
            len(customers),
            len(products),
            len(orders)
        )

        customers, products, orders = transform_all(
            customers, products, orders
        )

        logger.info("Data transformation completed")

        errors = validate_all(customers, products, orders)

        if errors:
            for error in errors:
                logger.warning(error)
        else:
            logger.info("Data validation passed")

        logger.info("Starting data loading")

        load_all(customers, products, orders)

        logger.info("Data loading completed")
        logger.info("E-Commerce ETL Pipeline completed successfully")

    except Exception:
        logger.exception("E-Commerce ETL Pipeline failed")
        raise


if __name__ == "__main__":
    main()
