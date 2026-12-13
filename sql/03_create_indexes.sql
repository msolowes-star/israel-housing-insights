
-- =====================================================
-- Israel Housing Insights
-- Script: 03_create_indexes.sql
-- Purpose: Optimize analytical query performance
-- =====================================================


-- 1. Transaction date index

CREATE INDEX IF NOT EXISTS idx_transactions_sale_date
ON transactions (sale_date);


-- 2. Sale year index

CREATE INDEX IF NOT EXISTS idx_transactions_sale_year
ON transactions (sale_year);


-- 3. City index

CREATE INDEX IF NOT EXISTS idx_transactions_city
ON transactions (city);


-- 4. Property category index

CREATE INDEX IF NOT EXISTS idx_transactions_category
ON transactions (property_category);


-- 5. Property type index

CREATE INDEX IF NOT EXISTS idx_transactions_property_type
ON transactions (property_type);


-- 6. Sale price index

CREATE INDEX IF NOT EXISTS idx_transactions_sale_price
ON transactions (sale_price);


-- 7. Source transaction identifier index

CREATE INDEX IF NOT EXISTS idx_transactions_source_id
ON transactions (transaction_id);


-- 8. Composite city and year index

CREATE INDEX IF NOT EXISTS idx_transactions_city_year
ON transactions (city, sale_year);


-- 9. Composite category and year index

CREATE INDEX IF NOT EXISTS idx_transactions_category_year
ON transactions (property_category, sale_year);


-- 10. Partial index for apartment price analysis

CREATE INDEX IF NOT EXISTS idx_apartment_analysis
ON transactions (city, sale_year, sale_price)
WHERE property_category = 'Apartment'
AND price_outlier_flag = FALSE;


-- 11. Update PostgreSQL query planner statistics

ANALYZE transactions;


-- 12. Verify indexes

SELECT
    indexname,
    pg_size_pretty(
        pg_relation_size(indexname::regclass)
    ) AS index_size
FROM pg_indexes
WHERE schemaname = 'public'
AND tablename = 'transactions'
ORDER BY indexname;


-- 13. Review database storage requirements

SELECT
    pg_size_pretty(
        pg_relation_size('transactions')
    ) AS table_size,

    pg_size_pretty(
        pg_indexes_size('transactions')
    ) AS total_index_size,

    pg_size_pretty(
        pg_total_relation_size('transactions')
    ) AS total_storage;
