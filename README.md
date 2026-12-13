
# Israel Housing Insights

## Israeli Real Estate Market Analysis

An end-to-end data analytics and machine learning project
examining residential real estate transactions across
20 major Israeli cities.

Developed as a Data Analytics Capstone Project at
Developers Institute.

**Author:** Moshe (Marc) Soloweszyk

**Project Status:** In Development

## Project Overview

This project explores historical residential real estate
transactions in Israel to identify market trends,
geographic differences, housing affordability patterns,
and relationships between housing prices and
macroeconomic indicators.

The project will combine data engineering, statistical
analysis, SQL, machine learning, and interactive
data visualization.

## Research Questions

- How have residential property prices changed over time?
- Which Israeli cities experienced the greatest price growth?
- How do housing prices vary across cities and property types?
- How do property characteristics relate to sale prices?
- What relationships exist between interest rates,
  inflation, and housing market activity?
- How accurately can machine learning models predict
  residential property sale prices?

## Dataset Overview

| Metric | Value |
|---|---:|
| Original transaction records | 712,959 |
| Cleaned residential records | 299,939 |
| Cities covered | 20 |
| Primary analysis period | 2015-2023 |
| Apartment records | 288,060 |
| House records | 11,879 |
| Master dataset columns | 28 |
| Median recorded sale price | NIS 1,694,000 |

## Data Sources

### Real Estate Transactions

- Source: OData Israel
- Publisher: Octopus Public Information for Everyone
- Dataset: Israeli Real Estate Transactions
- URL: https://odata.org.il/he/dataset/nadlan
- License: Creative Commons Attribution, as indicated
  by the source API metadata.

Original data provenance and field definitions
remain under review.

### Planned Economic Data Sources

- Bank of Israel
- Israel Central Bureau of Statistics (CBS)

Planned economic indicators include:

- Bank of Israel interest rates
- Consumer Price Index (CPI)
- Inflation rates
- Additional housing and economic indicators

## Data Cleaning and Validation

The original dataset underwent a structured data
validation and cleaning process.

| Processing Stage | Records Remaining |
|---|---:|
| Original dataset | 712,959 |
| Exact duplicate removal | 712,959 |
| Date filtering | 330,746 |
| Residential property filtering | 299,939 |
| Valid price filtering | 299,939 |

Data preparation included:

- Consolidation of 20 Excel datasets
- Column standardization
- Date and numeric type conversion
- Hebrew-to-English city name mapping
- Residential property classification
- Missing value identification
- Outlier identification
- Repeated identifier detection
- Creation of data quality flags

Original source files remain unchanged.

## Data Quality and Limitations

- Data coverage after 2023 is incomplete.
- Future-dated records were identified in the raw data.
- Extreme transaction prices require investigation.
- Repeated source identifiers require further validation.
- The property area field requires official confirmation.
- City-level analysis may obscure neighborhood differences.
- Recorded transactions may not represent the entire
  Israeli housing market.
- Economic relationships will be interpreted as
  associations rather than evidence of causation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical analysis |
| PostgreSQL | Relational database |
| SQL | Analytical queries |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| Tableau | Interactive dashboards |
| Git and GitHub | Version control |
| VS Code | Development environment |

## Project Structure

    israel-housing-insights/
    |
    |-- data/
    |   |-- raw/
    |   |-- processed/
    |   |-- external/
    |
    |-- scripts/
    |   |-- 01_inspect_data.py
    |   |-- 02_audit_data.py
    |   |-- 03_validate_data.py
    |   |-- 04_clean_data.py
    |
    |-- notebooks/
    |-- sql/
    |-- dashboards/
    |-- reports/
    |-- models/
    |
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

Data directories are maintained locally and are not
included in the GitHub repository.

## Project Roadmap

- [x] Project scope and research questions
- [x] Development environment setup
- [x] Data acquisition
- [x] Initial data inspection
- [x] Data quality audit
- [x] Detailed statistical validation
- [x] Data cleaning and consolidation
- [ ] PostgreSQL database development
- [ ] Exploratory data analysis
- [ ] Economic indicators integration
- [ ] Feature engineering
- [ ] Machine learning model development
- [ ] Chronological model evaluation
- [ ] Interactive Tableau dashboards
- [ ] Final project presentation

## Reproducing the Data Pipeline

Download the original datasets from the source listed
above and extract the 20 city Excel files into
the data/raw directory.

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the data processing scripts in sequence:

```bash
python scripts/01_inspect_data.py
python scripts/02_audit_data.py
python scripts/03_validate_data.py
python scripts/04_clean_data.py
```

## Acknowledgments

Developers Institute Data Analytics Bootcamp

Project guidance and feedback: Ziv Chen

Real estate data: OData Israel and Octopus Public
Information for Everyone
## PostgreSQL Database Development

The cleaned residential transaction dataset was imported into a PostgreSQL 18 database named `israel_housing`.

### Database Statistics

| Metric | Value |
|---|---:|
| Residential transaction records | 299,939 |
| Cities | 20 |
| Analysis period | 2015–2023 |
| Property types | 13 |
| Database columns | 29 |
| Database indexes | 11 |
| Analytical views | 7 |
| Database table and index storage | 130 MB |
| Bulk import execution time | 5.60 seconds |
| Filtered price analysis records | 299,596 |
| Filtered apartment records | 287,727 |

### Database Architecture

The database preserves the complete cleaned residential dataset, including data quality flags. Analytical SQL views provide filtered and aggregated datasets without modifying the underlying transaction records.

### SQL Scripts

| Script | Description |
|---|---|
| `01_create_schema.sql` | Creates the transaction table and database constraints |
| `02_validate_import.sql` | Validates imported records and data quality |
| `03_create_indexes.sql` | Creates indexes and updates query planner statistics |
| `04_create_views.sql` | Creates reusable analytical views |
| `05_market_analysis.sql` | Performs exploratory real estate market analysis |

### SQL Techniques

- Common Table Expressions (CTEs)
- Window functions
- LAG and RANK functions
- Conditional aggregation
- Percentile-based median calculations
- Year-over-year growth calculations
- Compound annual growth rate calculations
- Composite and partial indexes
- Reusable SQL views

### Preliminary Research Findings

- Median residential transaction prices increased by 39.09% between 2015 and 2023 across the combined 20-city dataset.
- Recorded residential transaction volume declined by 48.51% between 2021 and 2023.
- Beit Shemesh recorded the highest percentage growth in median prices among the 20 analyzed cities, at 65.09%.
- Tel Aviv-Yafo recorded the highest median residential transaction price in 2023, at NIS 3.75 million.
- Removing 343 flagged price outliers reduced the overall average transaction price by 26.74%, while the median declined by only 0.24%.
- Median apartment prices increased by 40.34%, while median house prices increased by 67.71%.

### Methodological Considerations

The analysis uses nominal transaction prices and does not represent a constant-quality housing price index. Changes in transaction composition, geographic coverage, property characteristics and source reporting may influence the results.

Price outliers are retained in the master dataset but excluded from filtered price statistics. Repeated source identifiers are retained pending further investigation. Price-per-square-meter calculations remain deferred until the source area field is verified.

Hebrew text storage was successfully verified for a sample record using UTF-8 hexadecimal encoding, although Windows terminal rendering remains an issue.

Economic relationships will be investigated in subsequent phases without assuming causality.