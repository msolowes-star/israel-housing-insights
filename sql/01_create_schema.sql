
-- =====================================================
-- Israel Housing Insights
-- Script: 01_create_schema.sql
-- Purpose: Create the residential transactions table
-- Database: israel_housing
-- =====================================================

CREATE TABLE IF NOT EXISTS transactions (

    -- Database-generated primary key
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    -- Transaction identification
    transaction_id TEXT,

    -- Transaction dates
    sale_date DATE NOT NULL,
    sale_year SMALLINT NOT NULL,
    sale_month SMALLINT NOT NULL,
    sale_quarter TEXT,

    -- Geographic information
    city TEXT NOT NULL,
    city_he TEXT,
    street TEXT,
    full_address TEXT,
    cadastral_id TEXT,
    polygon_id TEXT,

    -- Property classification
    property_type TEXT,
    property_type_he TEXT,
    property_category TEXT,

    -- Property characteristics
    sale_price NUMERIC NOT NULL,
    area_candidate NUMERIC,
    rooms NUMERIC,
    floor_original TEXT,
    building_year NUMERIC,
    building_floors NUMERIC,

    -- Data quality flags
    price_outlier_flag BOOLEAN,
    area_outlier_flag BOOLEAN,
    rooms_outlier_flag BOOLEAN,
    missing_area_flag BOOLEAN,
    missing_rooms_flag BOOLEAN,
    repeated_id_flag BOOLEAN,
    unmapped_city_flag BOOLEAN,

    -- Data provenance
    source_file TEXT,

    -- Data integrity constraints
    CONSTRAINT valid_sale_price
        CHECK (sale_price > 0),

    CONSTRAINT valid_sale_month
        CHECK (sale_month BETWEEN 1 AND 12),

    CONSTRAINT valid_sale_year
        CHECK (sale_year BETWEEN 2015 AND 2023)
);

-- Document the table

COMMENT ON TABLE transactions IS
'Cleaned residential real estate transactions across
20 Israeli cities between 2015 and 2023.';

COMMENT ON COLUMN transactions.transaction_id IS
'Original source identifier; not necessarily unique.';

COMMENT ON COLUMN transactions.area_candidate IS
'Candidate property area field pending official
confirmation of its definition and measurement units.';
