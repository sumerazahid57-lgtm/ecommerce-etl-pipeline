
# E-Commerce End-to-End ETL Data Pipeline

## Project Overview

This project demonstrates an end-to-end batch ETL (Extract, Transform, Load) pipeline built using Python, Pandas, and PostgreSQL.

The pipeline extracts raw e-commerce data from CSV files, cleans and transforms the data, validates data quality, and loads the processed records into a PostgreSQL database.

It also includes automated tests, logging, error handling, and SQL analytics to demonstrate practical Data Engineering skills.

## Project Objectives

- Extract data from multiple CSV source files.
- Clean and transform raw data using Python and Pandas.
- Validate data quality and identify data issues.
- Load processed data into PostgreSQL.
- Build reusable ETL components.
- Implement logging and error handling.
- Protect against duplicate data loading.
- Write automated unit tests.
- Analyze business performance using SQL.

## Technologies

- Python 3
- Pandas
- PostgreSQL
- SQL
- SQLAlchemy
- Psycopg
- Python-dotenv
- Linux (Ubuntu / WSL2)
- Git and GitHub
- DBeaver

## Project Structure

```text
ecommerce-etl-pipeline/
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   └── orders.csv
│   └── processed/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── database.py
│   ├── load.py
│   ├── logger.py
│   └── main.py
├── sql/
│   └── analytics.sql
├── tests/
│   └── test_pipeline.py
├── logs/
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

## ETL Pipeline Architecture

```text
Raw CSV Files
     |
     v
Data Extraction
     |
     v
Data Transformation
     |
     v
Data Quality Validation
     |
     v
PostgreSQL Database
     |
     v
SQL Business Analytics
```

## Data Sources

The project uses three CSV files:

| File | Description |
|---|---|
| customers.csv | Customer information |
| products.csv | Product details and prices |
| orders.csv | Customer orders and quantities |

Each source file contains 10 sample records.

## Data Transformation

The transformation process includes:

- Removing unnecessary whitespace.
- Standardizing customer email addresses.
- Handling missing email values.
- Converting product prices into numeric values.
- Converting order dates into datetime values.
- Converting order quantities into numeric values.
- Preserving distinct customer records.

## Data Quality Validation

The pipeline validates:

- Duplicate customer IDs.
- Duplicate product IDs.
- Duplicate order IDs.
- Missing customer information.
- Invalid product prices.
- Invalid order quantities.
- Invalid order dates.
- Customer and product references in orders.

Missing customer emails are retained as missing values and reported as a data quality warning.

## Database Integration

PostgreSQL is used as the target database.

The project uses SQLAlchemy and Psycopg to establish the database connection and load the transformed datasets into three tables:

- ecommerce.customers
- ecommerce.products
- ecommerce.orders

The loading process uses database transactions and checks whether target tables already contain records before inserting data. Loading is cancelled if the tables are not empty, protecting existing records from accidental duplicate insertion.

Database credentials are stored locally in an environment file and excluded from Git.

## Logging and Error Handling

The project includes a logging system that:

- Records pipeline execution.
- Tracks extraction and transformation.
- Records validation warnings.
- Reports successful loading.
- Captures exceptions and errors.
- Writes logs to a local log file.

## Automated Testing

The project includes 8 automated unit tests covering:

- Customer data cleaning.
- Missing email preservation.
- Product price conversion.
- Order data conversion.
- Data validation.
- Duplicate customer IDs.
- Invalid product prices.
- Invalid customer references.

All 8 tests passed successfully.

## SQL Analytics

Five SQL reports are included in `sql/analytics.sql`:

1. Total orders, items sold, and revenue.
2. Revenue by product category.
3. Top-selling products.
4. Customer spending analysis.
5. Daily sales analysis.

### Sample Business Results

| Metric | Result |
|---|---:|
| Total orders | 10 |
| Total items sold | 22 |
| Total revenue | Rs. 534,700 |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sumerazahid57-lgtm/ecommerce-etl-pipeline.git
cd ecommerce-etl-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure database credentials

Create a local `.env` file in the project root:

```text
DB_HOST=your_database_host
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_username
DB_PASSWORD=your_database_password
```

Configure PostgreSQL and create the required `ecommerce` schema and tables before running the pipeline.

Never commit your `.env` file or expose database credentials.

## Running the Pipeline

From the project root, with the virtual environment activated:

```bash
python src/main.py
```

**Important:** The current loader is designed for an initial load into empty target tables. It cancels loading when target tables already contain records.

## Running Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Running SQL Analytics

Open `sql/analytics.sql` in a PostgreSQL SQL editor, such as DBeaver, and execute the queries individually.

## Project Scope and Limitations

This is a local batch ETL portfolio project using sample e-commerce data.

The current implementation does not include:

- Cloud deployment.
- Workflow orchestration or scheduling.
- Incremental data loading.
- Streaming data processing.
- Production-scale monitoring.

These are potential future enhancements.

## Learning Outcomes

This project demonstrates practical experience with:

- Python-based ETL development.
- Data cleaning and transformation.
- Data quality validation.
- PostgreSQL database integration.
- SQL analytics.
- Automated testing.
- Logging and exception handling.
- Linux command-line workflows.
- Git and GitHub version control.

## Project Status

Completed: Initial end-to-end batch ETL pipeline and SQL analytics implementation.
