
-- =====================================================
-- Israel Housing Insights
-- Script: 02_validate_import.sql
-- Purpose: Validate imported PostgreSQL data
-- =====================================================


-- 1. Overall dataset validation

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT city) AS total_cities,
    MIN(sale_date) AS earliest_transaction,
    MAX(sale_date) AS latest_transaction,
    MIN(sale_price) AS minimum_price,
    MAX(sale_price) AS maximum_price,
    ROUND(AVG(sale_price), 2) AS average_price,
    PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY sale_price)
        AS median_price
FROM transactions;


-- 2. Annual transaction coverage

SELECT
    sale_year,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY sale_year
ORDER BY sale_year;


-- 3. City-level transaction coverage

SELECT
    city,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY city
ORDER BY transaction_count DESC;


-- 4. Property category distribution

SELECT
    property_category,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY property_category
ORDER BY transaction_count DESC;


-- 5. Property type distribution

SELECT
    property_type,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY property_type
ORDER BY transaction_count DESC;


-- 6. Data quality flags

SELECT
    COUNT(*) FILTER (
        WHERE price_outlier_flag
    ) AS price_outliers,

    COUNT(*) FILTER (
        WHERE area_outlier_flag
    ) AS area_outliers,

    COUNT(*) FILTER (
        WHERE rooms_outlier_flag
    ) AS rooms_outliers,

    COUNT(*) FILTER (
        WHERE missing_area_flag
    ) AS missing_area,

    COUNT(*) FILTER (
        WHERE missing_rooms_flag
    ) AS missing_rooms,

    COUNT(*) FILTER (
        WHERE repeated_id_flag
    ) AS repeated_id_records,

    COUNT(*) FILTER (
        WHERE unmapped_city_flag
    ) AS unmapped_cities

FROM transactions;


-- 7. Missing essential values

SELECT
    COUNT(*) FILTER (
        WHERE sale_date IS NULL
    ) AS missing_dates,

    COUNT(*) FILTER (
        WHERE sale_price IS NULL
    ) AS missing_prices,

    COUNT(*) FILTER (
        WHERE city IS NULL
    ) AS missing_cities,

    COUNT(*) FILTER (
        WHERE property_type IS NULL
    ) AS missing_property_types

FROM transactions;


-- 8. Verify Hebrew text preservation

SELECT DISTINCT
    city,
    city_he
FROM transactions
ORDER BY city;


-- 9. Primary key and source identifier validation

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT id) AS unique_database_ids,
    COUNT(DISTINCT transaction_id)
        AS unique_source_ids,
    COUNT(*) FILTER (
        WHERE transaction_id IS NULL
    ) AS missing_source_ids
FROM transactions;


-- 10. Review extreme transaction prices

SELECT
    id,
    sale_date,
    city,
    property_type,
    sale_price,
    area_candidate,
    rooms,
    price_outlier_flag
FROM transactions
ORDER BY sale_price DESC
LIMIT 10;


-- 11. Verify consistency of date fields

SELECT
    COUNT(*) FILTER (
        WHERE sale_year <> EXTRACT(YEAR FROM sale_date)
    ) AS inconsistent_years,

    COUNT(*) FILTER (
        WHERE sale_month <> EXTRACT(MONTH FROM sale_date)
    ) AS inconsistent_months

FROM transactions;
