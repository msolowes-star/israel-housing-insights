
-- =====================================================
-- Israel Housing Insights
-- Script: 05_market_analysis.sql
-- Purpose: Exploratory real estate market analysis
-- =====================================================


-- 1. Annual market trends and year-over-year growth

WITH annual_trends AS (

    SELECT
        sale_year,
        total_transactions,
        average_price,
        median_price,

        LAG(median_price) OVER (
            ORDER BY sale_year
        ) AS previous_median_price,

        LAG(total_transactions) OVER (
            ORDER BY sale_year
        ) AS previous_transactions

    FROM vw_annual_market_summary

)

SELECT
    sale_year,
    total_transactions,
    average_price,
    median_price,

    ROUND(
        100.0 *
        (median_price - previous_median_price)
        / NULLIF(previous_median_price, 0),
        2
    ) AS median_price_yoy_pct,

    ROUND(
        100.0 *
        (total_transactions - previous_transactions)
        / NULLIF(previous_transactions, 0),
        2
    ) AS transaction_volume_yoy_pct

FROM annual_trends
ORDER BY sale_year;


-- 2. City price rankings in 2023

SELECT
    RANK() OVER (
        ORDER BY median_price DESC
    ) AS price_rank,

    city,
    total_transactions,
    valid_price_transactions,
    average_price,
    median_price

FROM vw_city_annual_trends
WHERE sale_year = 2023
ORDER BY price_rank, city;


-- 3. Median price growth by city: 2015-2023

WITH city_growth AS (

    SELECT
        city,

        MAX(
            CASE WHEN sale_year = 2015
            THEN median_price END
        ) AS median_2015,

        MAX(
            CASE WHEN sale_year = 2023
            THEN median_price END
        ) AS median_2023

    FROM vw_city_annual_trends
    GROUP BY city

)

SELECT
    city,
    median_2015,
    median_2023,

    ROUND(
        median_2023 - median_2015,
        2
    ) AS absolute_price_growth,

    ROUND(
        100.0 * (median_2023 - median_2015)
        / NULLIF(median_2015, 0),
        2
    ) AS total_growth_pct,

    ROUND(
        (
            POWER(
                median_2023
                / NULLIF(median_2015, 0),
                1.0 / 8
            ) - 1
        ) * 100,
        2
    ) AS annualized_growth_pct

FROM city_growth
ORDER BY total_growth_pct DESC;


-- 4. Apartment versus house price trends

SELECT
    sale_year,
    property_category,
    COUNT(*) AS valid_price_transactions,

    ROUND(
        AVG(sale_price), 2
    ) AS average_price,

    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY sale_price)::NUMERIC,
        2
    ) AS median_price

FROM vw_price_analysis
GROUP BY sale_year, property_category
ORDER BY sale_year, property_category;


-- 5. Apartment prices by number of rooms in 2023

SELECT
    rooms,
    COUNT(*) AS transaction_count,

    ROUND(
        AVG(sale_price), 2
    ) AS average_price,

    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY sale_price)::NUMERIC,
        2
    ) AS median_price

FROM vw_apartment_analysis

WHERE sale_year = 2023
AND rooms BETWEEN 1 AND 7
AND missing_rooms_flag = FALSE
AND rooms_outlier_flag = FALSE

GROUP BY rooms
HAVING COUNT(*) >= 100
ORDER BY rooms;


-- 6. Four-room standard apartment comparison
-- A more comparable property segment across cities

SELECT
    city,
    COUNT(*) AS transaction_count,

    ROUND(
        AVG(sale_price), 2
    ) AS average_price,

    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY sale_price)::NUMERIC,
        2
    ) AS median_price

FROM vw_apartment_analysis

WHERE sale_year = 2023
AND property_type = 'Standard Apartment'
AND rooms = 4
AND missing_rooms_flag = FALSE
AND rooms_outlier_flag = FALSE

GROUP BY city
HAVING COUNT(*) >= 30
ORDER BY median_price DESC;


-- 7. Transaction volume change: 2021-2023

WITH city_volume AS (

    SELECT
        city,

        SUM(
            CASE WHEN sale_year = 2021
            THEN total_transactions ELSE 0 END
        ) AS transactions_2021,

        SUM(
            CASE WHEN sale_year = 2023
            THEN total_transactions ELSE 0 END
        ) AS transactions_2023

    FROM vw_city_annual_trends
    GROUP BY city

)

SELECT
    city,
    transactions_2021,
    transactions_2023,

    ROUND(
        100.0 *
        (transactions_2023 - transactions_2021)
        / NULLIF(transactions_2021, 0),
        2
    ) AS volume_change_pct

FROM city_volume
ORDER BY volume_change_pct;


-- 8. Beit Shemesh historical market trends

SELECT
    sale_year,
    total_transactions,
    valid_price_transactions,
    average_price,
    median_price

FROM vw_city_annual_trends
WHERE city = 'Beit Shemesh'
ORDER BY sale_year;


-- 9. Quarterly market activity

SELECT
    sale_year,

    EXTRACT(
        QUARTER FROM sale_date
    )::INTEGER AS quarter,

    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE price_outlier_flag = FALSE
    ) AS valid_price_transactions,

    ROUND(
        (
            PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY sale_price)
            FILTER (
                WHERE price_outlier_flag = FALSE
            )
        )::NUMERIC,
        2
    ) AS median_price

FROM transactions

GROUP BY
    sale_year,
    EXTRACT(QUARTER FROM sale_date)

ORDER BY sale_year, quarter;
