
-- =====================================================
-- Israel Housing Insights
-- Script: 04_create_views.sql
-- Purpose: Create reusable analytical views
-- =====================================================


-- 1. Complete residential dataset

CREATE OR REPLACE VIEW vw_residential_transactions AS

SELECT *
FROM transactions;


-- 2. Filtered dataset for price analysis

CREATE OR REPLACE VIEW vw_price_analysis AS

SELECT *
FROM transactions
WHERE price_outlier_flag = FALSE;


-- 3. Apartment-specific analysis

CREATE OR REPLACE VIEW vw_apartment_analysis AS

SELECT *
FROM vw_price_analysis
WHERE property_category = 'Apartment';


-- 4. Annual market summary

CREATE OR REPLACE VIEW vw_annual_market_summary AS

SELECT
    sale_year,

    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE price_outlier_flag = FALSE
    ) AS valid_price_transactions,

    COUNT(*) FILTER (
        WHERE price_outlier_flag = TRUE
    ) AS excluded_price_outliers,

    ROUND(
        AVG(sale_price) FILTER (
            WHERE price_outlier_flag = FALSE
        ), 2
    ) AS average_price,

    ROUND(
        (
            PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY sale_price)
            FILTER (
                WHERE price_outlier_flag = FALSE
            )
        )::NUMERIC, 2
    ) AS median_price

FROM transactions
GROUP BY sale_year;


-- 5. City-level market summary

CREATE OR REPLACE VIEW vw_city_market_summary AS

SELECT
    city,
    city_he,

    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE price_outlier_flag = FALSE
    ) AS valid_price_transactions,

    ROUND(
        AVG(sale_price) FILTER (
            WHERE price_outlier_flag = FALSE
        ), 2
    ) AS average_price,

    ROUND(
        (
            PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY sale_price)
            FILTER (
                WHERE price_outlier_flag = FALSE
            )
        )::NUMERIC, 2
    ) AS median_price

FROM transactions
GROUP BY city, city_he;


-- 6. Annual market trends by city

CREATE OR REPLACE VIEW vw_city_annual_trends AS

SELECT
    city,
    sale_year,

    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE price_outlier_flag = FALSE
    ) AS valid_price_transactions,

    ROUND(
        AVG(sale_price) FILTER (
            WHERE price_outlier_flag = FALSE
        ), 2
    ) AS average_price,

    ROUND(
        (
            PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY sale_price)
            FILTER (
                WHERE price_outlier_flag = FALSE
            )
        )::NUMERIC, 2
    ) AS median_price

FROM transactions
GROUP BY city, sale_year;


-- 7. Monthly market summary

CREATE OR REPLACE VIEW vw_monthly_market_summary AS

SELECT
    DATE_TRUNC('month', sale_date)::DATE
        AS month_start,

    sale_year,
    sale_month,

    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE price_outlier_flag = FALSE
    ) AS valid_price_transactions,

    ROUND(
        AVG(sale_price) FILTER (
            WHERE price_outlier_flag = FALSE
        ), 2
    ) AS average_price,

    ROUND(
        (
            PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY sale_price)
            FILTER (
                WHERE price_outlier_flag = FALSE
            )
        )::NUMERIC, 2
    ) AS median_price

FROM transactions
GROUP BY
    DATE_TRUNC('month', sale_date)::DATE,
    sale_year,
    sale_month;


-- =====================================================
-- Validate analytical views
-- =====================================================


-- Verify that all views exist

SELECT table_name
FROM information_schema.views
WHERE table_schema = 'public'
ORDER BY table_name;


-- Verify record counts

SELECT
    'Complete residential dataset' AS dataset,
    COUNT(*) AS records
FROM vw_residential_transactions

UNION ALL

SELECT
    'Filtered price analysis',
    COUNT(*)
FROM vw_price_analysis

UNION ALL

SELECT
    'Filtered apartment analysis',
    COUNT(*)
FROM vw_apartment_analysis;


-- Verify aggregated view coverage

SELECT
    'Annual market summary' AS view_name,
    COUNT(*) AS records
FROM vw_annual_market_summary

UNION ALL

SELECT
    'City market summary',
    COUNT(*)
FROM vw_city_market_summary

UNION ALL

SELECT
    'City annual trends',
    COUNT(*)
FROM vw_city_annual_trends

UNION ALL

SELECT
    'Monthly market summary',
    COUNT(*)
FROM vw_monthly_market_summary;


-- Preview annual market trends

SELECT *
FROM vw_annual_market_summary
ORDER BY sale_year;


-- Compare unfiltered and filtered prices

SELECT
    'Unfiltered' AS dataset,
    COUNT(*) AS records,
    ROUND(AVG(sale_price), 2) AS average_price,
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY sale_price)::NUMERIC,
        2
    ) AS median_price
FROM transactions

UNION ALL

SELECT
    'Filtered',
    COUNT(*),
    ROUND(AVG(sale_price), 2),
    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY sale_price)::NUMERIC,
        2
    )
FROM vw_price_analysis;
