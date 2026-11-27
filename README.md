# Retail Sales ETL & Analysis Pipeline

An end-to-end beginner data engineering project using Python, Pandas,
PySpark, SQLite and SQL.

## Overview

This project extracts retail orders, customers and product data from CSV
files, transforms and joins them using PySpark, validates the resulting
records, and loads them into SQLite for analysis.

## Technologies

- Python
- Pandas
- PySpark
- SQLite
- SQL

## Architecture

CSV files -> Pandas extraction -> PySpark transformations ->
Data quality validation -> SQLite -> SQL analytics

## Project structure

```text
Retail-Sales-ETL-Pipeline/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── generate_data.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── pipeline.py
├── sql/analytics.sql
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10 or 3.11
- Java 11 or 17
- pip

## Setup

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

From the project root:

```bash
python -m src.pipeline
```

The program generates sample CSVs, performs transformations and validation,
and creates `data/processed/retail_sales.db`.

## SQL analysis

Run the queries in `sql/analytics.sql` against the generated SQLite database
to inspect revenue, monthly trends, product performance and customer spending.

## Learning outcomes

- Building a modular ETL pipeline
- Reading structured CSV files with Pandas
- Joining and transforming data with PySpark
- Performing basic data-quality validation
- Loading data into SQLite
- Writing SQL analytical queries

## Future improvements

- Add Parquet output
- Add incremental loading
- Add automated tests and logging
- Schedule the pipeline with Apache Airflow
- Create a Power BI dashboard

## Author

Abhitesh and avivishwakarma1.
