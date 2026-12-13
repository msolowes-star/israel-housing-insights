
"""
Israel Housing Insights
Script: 05_load_postgres.py

Purpose:
Load the cleaned residential transaction dataset
into PostgreSQL using the COPY bulk-loading method.
"""

import os
import csv
import time
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


# --------------------------------------------------
# Project configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

CSV_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "israel_housing_master.csv"
)

load_dotenv(BASE_DIR / ".env")

EXPECTED_ROWS = 299939

COLUMNS = [
    "transaction_id",
    "sale_date",
    "sale_year",
    "sale_month",
    "sale_quarter",
    "city",
    "city_he",
    "street",
    "full_address",
    "cadastral_id",
    "polygon_id",
    "property_type",
    "property_type_he",
    "property_category",
    "sale_price",
    "area_candidate",
    "rooms",
    "floor_original",
    "building_year",
    "building_floors",
    "price_outlier_flag",
    "area_outlier_flag",
    "rooms_outlier_flag",
    "missing_area_flag",
    "missing_rooms_flag",
    "repeated_id_flag",
    "unmapped_city_flag",
    "source_file",
]


def main():

    print("=" * 60)
    print("ISRAEL HOUSING INSIGHTS")
    print("POSTGRESQL DATA IMPORT")
    print("=" * 60)

    start_time = time.time()

    # Verify that the master CSV exists

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {CSV_PATH}"
        )

    # Verify database configuration

    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise ValueError(
            f"Missing configuration: {missing_variables}"
        )

    # Verify CSV column names and order

    with open(
        CSV_PATH,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.reader(file)
        header = next(reader)

        if header != COLUMNS:
            raise ValueError(
                "CSV columns do not match database schema."
            )

    print("\nDataset located successfully.")
    print("CSV column structure verified.")
    print(f"Expected records: {EXPECTED_ROWS:,}")

    connection = None

    try:

        # Connect to PostgreSQL

        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
        )

        connection.set_client_encoding("UTF8")

        print("\nConnected to PostgreSQL successfully.")

        with connection.cursor() as cursor:

            # Prevent accidental duplicate imports

            cursor.execute(
                "LOCK TABLE public.transactions "
                "IN ACCESS EXCLUSIVE MODE;"
            )

            cursor.execute(
                "SELECT COUNT(*) FROM public.transactions;"
            )

            existing_rows = cursor.fetchone()[0]

            if existing_rows != 0:
                raise RuntimeError(
                    f"Table already contains "
                    f"{existing_rows:,} records. "
                    "Import cancelled to prevent duplicates."
                )

            print("Transactions table is empty.")
            print("\nImporting transaction records...")

            # Build COPY statement

            column_names = ", ".join(COLUMNS)

            copy_sql = f"""
                COPY public.transactions ({column_names})
                FROM STDIN
                WITH (
                    FORMAT CSV,
                    HEADER TRUE,
                    DELIMITER ',',
                    ENCODING 'UTF8'
                );
            """

            # Import the CSV using PostgreSQL COPY

            with open(
                CSV_PATH,
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as file:

                cursor.copy_expert(copy_sql, file)

            # Validate imported record count

            cursor.execute(
                "SELECT COUNT(*) FROM public.transactions;"
            )

            imported_rows = cursor.fetchone()[0]

            if imported_rows != EXPECTED_ROWS:
                raise ValueError(
                    f"Expected {EXPECTED_ROWS:,} records, "
                    f"but imported {imported_rows:,}."
                )

            # Validate city coverage and date range

            cursor.execute("""
                SELECT
                    COUNT(DISTINCT city),
                    MIN(sale_date),
                    MAX(sale_date),
                    MIN(sale_price),
                    MAX(sale_price)
                FROM public.transactions;
            """)

            (
                city_count,
                min_date,
                max_date,
                min_price,
                max_price,
            ) = cursor.fetchone()

            if city_count != 20:
                raise ValueError(
                    f"Expected 20 cities, found {city_count}."
                )

            # Save changes only after validation

            connection.commit()

            print("\n" + "=" * 60)
            print("IMPORT SUCCESSFUL")
            print("=" * 60)

            print(f"Imported records: {imported_rows:,}")
            print(f"Cities: {city_count}")
            print(f"Earliest sale date: {min_date}")
            print(f"Latest sale date: {max_date}")
            print(f"Minimum price: NIS {min_price:,.2f}")
            print(f"Maximum price: NIS {max_price:,.2f}")

            elapsed = time.time() - start_time

            print(f"Execution time: {elapsed:.2f} seconds")

    except Exception as error:

        if connection is not None:
            connection.rollback()

        print("\nIMPORT FAILED")
        print(f"Error: {error}")
        print("Any uncommitted database changes were rolled back.")

        raise

    finally:

        if connection is not None:
            connection.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()
