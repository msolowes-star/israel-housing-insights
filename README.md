
# Israel Housing Insights

## Israeli Real Estate Market Analysis

An end-to-end data analytics and machine learning
project examining residential real estate transactions,
economic conditions and housing affordability across
20 major Israeli cities.

Developed as a Data Analytics Capstone Project at
Developers Institute.

**Author:** Moshe (Marc) Soloweszyk

**Project Status:** In Development

**Current Phase:** Economic and Residential Market Integration

---

## Project Overview

This project investigates historical residential real
estate transactions in Israel to identify market trends,
geographic differences, property-level price patterns,
housing affordability challenges and relationships
between housing markets and macroeconomic conditions.

The project combines:

- Data engineering and quality validation
- Relational database development
- SQL analytics
- Exploratory data analysis
- Economic indicators analysis
- Mortgage financing simulations
- Housing affordability modeling
- Statistical analysis
- Machine learning
- Interactive data visualization

The primary analytical period is 2015-2023.

## Research Questions

- How have residential property prices changed over time?
- Which Israeli cities experienced the greatest price growth?
- How do housing prices vary across cities and property types?
- How do property characteristics relate to sale prices?
- How have inflation, wages and interest rates evolved?
- How have mortgage financing costs affected modeled affordability?
- What relationships exist between economic conditions
  and residential market activity?
- How accurately can machine learning models predict
  residential property sale prices?

---

## Project Highlights

| Metric | Value |
|---|---:|
| Original transaction records | 712,959 |
| Cleaned residential records | 299,939 |
| Cities covered | 20 |
| Residential property types | 13 |
| Primary analytical period | 2015-2023 |
| Monthly economic variables | 92 |
| Monthly economic observations | 108 |
| Consolidated economic data files | 97 |
| Tableau-ready economic datasets | 16 |
| Economic validation checks passed | 3,055 |
| Failed economic validation checks | 0 |

---

## Key Research Findings

### Residential Real Estate Market

Preliminary SQL analysis identified the following
patterns across the combined 20-city dataset:

- Median residential transaction prices increased
  by 39.09% between 2015 and 2023.
- Recorded residential transaction volume declined
  by 48.51% between 2021 and 2023.
- Beit Shemesh recorded the highest percentage
  growth in median residential transaction prices,
  at 65.09%.
- Tel Aviv-Yafo recorded the highest median
  residential transaction price in 2023,
  at NIS 3.75 million.
- Median apartment prices increased by 40.34%.
- Median house prices increased by 67.71%.
- Removing 343 flagged price outliers reduced
  the average transaction price by 26.74%,
  while the median declined by only 0.24%.

These results represent recorded transaction prices
rather than a constant-quality housing price index.

### Property Characteristics

Exploratory analysis examined:

- Residential property types
- Apartment room counts
- Four-room apartment price benchmarks
- Candidate property area measurements
- Building age
- Building height
- Absolute floor position
- Relative floor position
- Geographic differences in property premiums

The analysis incorporated stratified comparisons
by city, transaction year and property characteristics
to reduce the influence of market composition.

Property area measurements and floor classifications
remain provisional pending further source verification.

### National Economic Conditions

Between 2015 and 2023:

| Economic indicator | Cumulative growth |
|---|---:|
| Nominal housing prices | 52.90% |
| Real housing prices | 37.47% |
| Nominal wages | 34.36% |
| Real wages | 20.79% |
| Consumer prices | 11.24% |

National housing prices increased substantially
faster than both nominal and real wages.

The national housing-price-to-wage index reached
113.88 in 2023, relative to a 2015 baseline of 100.

### Monetary Policy and Mortgage Financing

The Bank of Israel year-end policy interest rate
increased from 0.10% in 2021 to 4.75% in 2023.

Average fixed non-indexed mortgage rates increased
from approximately 3.06% to 5.02% over the same period.

The analysis examined:

- Policy and mortgage rate relationships
- Monthly and annual rate changes
- Mortgage-policy interest rate spreads
- Pearson and Spearman correlations
- Lagged correlations
- Monetary policy regime sensitivity
- Alternative mortgage duration scenarios
- Mortgage borrowing capacity

Observed statistical relationships are interpreted
as associations rather than causal estimates.

### Housing Affordability

The primary benchmark assumes:

- A NIS 1,500,000 property in 2015
- A 70% loan-to-value ratio
- A 25-year mortgage
- Fixed non-indexed financing
- Property values adjusted using the national
  housing price index

| Benchmark measure | 2015 | 2023 |
|---|---:|---:|
| Property value | NIS 1,500,000 | NIS 2,293,471 |
| Required down payment | NIS 450,000 | NIS 688,041 |
| Monthly mortgage repayment | NIS 5,138 | NIS 9,406 |
| Repayment relative to one average gross wage | 53.69% | 73.20% |

Modeled monthly mortgage repayments increased
by 83.06%, substantially exceeding nominal wage
growth of 34.36%.

The financing-adjusted affordability pressure
index reached 136.35 in 2023, compared with
113.88 for the traditional price-to-wage index.

Additional analysis examined:

- Single and multiple income scenarios
- Down payment savings requirements
- Alternative loan-to-value ratios
- Alternative mortgage durations
- Lifetime financing costs
- Financing-adjusted affordability indices

### Affordability Decomposition

A Shapley-style decomposition allocated changes
in modeled mortgage repayment burden across
property prices, financing rates and wages.

| Factor | Contribution, 2015-2023 |
|---|---:|
| Property price changes | +27.09 pp |
| Financing rate changes | +11.60 pp |
| Wage changes | -19.17 pp |
| Net change in repayment burden | +19.52 pp |

Contributions are expressed in percentage points
of the modeled repayment-to-income ratio.

The decomposition represents mathematical
attribution within the specified financing model,
not causal economic estimation.

---

## Housing Affordability Executive Dashboard

![Housing Affordability Executive Dashboard](dashboards/economic_indicators/housing_affordability_executive_dashboard.png)

[View the executive dashboard as a PDF](dashboards/economic_indicators/housing_affordability_executive_dashboard.pdf)

The dashboard summarizes national housing prices,
wages, mortgage repayments, financing-adjusted
affordability, alternative income scenarios and
affordability decomposition.

---

## Dataset Overview

### Residential Real Estate Transactions

| Metric | Value |
|---|---:|
| Original transaction records | 712,959 |
| Cleaned residential records | 299,939 |
| Cities covered | 20 |
| Apartment records | 288,060 |
| House records | 11,879 |
| Master dataset columns | 28 |
| Median recorded sale price | NIS 1,694,000 |

### Geographic Coverage

The residential transaction dataset covers:

| City | City |
|---|---|
| Jerusalem | Tel Aviv-Yafo |
| Haifa | Beer Sheva |
| Petah Tikva | Netanya |
| Ashdod | Rishon LeZion |
| Ramat Gan | Holon |
| Ashkelon | Bat Yam |
| Rehovot | Bnei Brak |
| Hadera | Beit Shemesh |
| Herzliya | Modiin-Maccabim-Reut |
| Kfar Saba | Raanana |

### Consolidated Economic Datasets

| Dataset | Rows | Variables |
|---|---:|---:|
| Monthly historical, 2014-2023 | 120 | 92 |
| Monthly analytical, 2015-2023 | 108 | 92 |
| Annual historical, 2014-2023 | 10 | 46 |
| Annual analytical, 2015-2023 | 9 | 46 |

Both analytical economic master datasets contain
zero missing values.

Historical observations from 2014 are retained
for historical comparisons and lagged calculations.

---

## Data Sources

### Real Estate Transactions

- Source: OData Israel
- Publisher: Octopus Public Information for Everyone
- Dataset: Israeli Real Estate Transactions
- URL: https://odata.org.il/he/dataset/nadlan
- License: Creative Commons Attribution, as indicated
  by the source API metadata.

Original data provenance, applicable source terms
and field definitions remain under review.

### Israel Central Bureau of Statistics (CBS)

- Website: https://www.cbs.gov.il/
- Consumer Price Index
- National housing price index
- Wage statistics distributed through Bank of Israel

### Bank of Israel (BOI)

- Website: https://www.boi.org.il/
- Daily monetary policy interest rates
- Average monthly wages
- CPI-indexed mortgage interest rates
- Fixed CPI-indexed mortgage interest rates
- Fixed non-indexed mortgage interest rates

Original economic source files and available
source metadata are archived locally.

---

## Data Cleaning and Validation

The original residential dataset underwent a
structured validation and cleaning process.

| Processing stage | Records remaining |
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

The master dataset preserves flagged observations.
Subsequent analytical datasets apply additional
filters appropriate to each research question.

---

## PostgreSQL Database Development

The cleaned residential transaction dataset
was imported into a PostgreSQL 18 database
named `israel_housing`.

### Database Statistics

| Metric | Value |
|---|---:|
| Residential transaction records | 299,939 |
| Cities | 20 |
| Analysis period | 2015-2023 |
| Property types | 13 |
| Database columns | 29 |
| Database indexes | 11 |
| Analytical views | 7 |
| Database table and index storage | 130 MB |
| Bulk import execution time | 5.60 seconds |
| Filtered SQL price analysis records | 299,596 |
| Filtered SQL apartment records | 287,727 |

### Database Architecture

The database preserves the complete cleaned
residential dataset, including data quality flags.

Analytical SQL views provide filtered and
aggregated datasets without modifying the
underlying transaction records.

### SQL Scripts

| Script | Description |
|---|---|
| `01_create_schema.sql` | Transaction table and constraints |
| `02_validate_import.sql` | Import and data quality validation |
| `03_create_indexes.sql` | Index creation and query optimization |
| `04_create_views.sql` | Reusable analytical views |
| `05_market_analysis.sql` | Exploratory market analysis |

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

---

## Analytical Notebooks

| Notebook | Description | Status |
|---|---|---|
| `01_database_connection.ipynb` | PostgreSQL connectivity and data access | Complete |
| `02_data_quality_analysis.ipynb` | Data quality and residential market exploratory analysis | Complete |
| `03_economic_indicators_analysis.ipynb` | Economic indicators, mortgage financing and housing affordability | Complete |
| `04_integrated_market_analysis.ipynb` | Integrated residential and economic market analysis | Planned |

### Economic Analysis Deliverables

| Deliverable | Count |
|---|---:|
| Consolidated economic master datasets | 4 |
| Specialized analytical datasets | 77 |
| Tableau-ready CSV datasets | 16 |
| Metadata and audit documentation files | 7 |
| Total consolidated export files | 104 |
| Executive dashboard files | 2 |

The economic data architecture includes:

- Parquet analytical datasets
- Tableau-compatible CSV exports
- Dataset manifests
- Variable inventories
- SHA-256 file checksums
- Validation reports
- Project metadata
- Independent disk-based audit documentation

### Economic Validation Results

| Validation stage | Passed | Failed |
|---|---:|---:|
| Monthly economic master | 18 | 0 |
| Annual economic master | 19 | 0 |
| Specialized dataset registry | 692 | 0 |
| Tableau dataset registry | 186 | 0 |
| Dataset exports | 679 | 0 |
| Independent disk-based audit | 1,461 | 0 |
| Total | 3,055 | 0 |

All 97 economic data files were independently
reloaded and verified against their recorded
SHA-256 checksums.

---

## Data Quality and Analytical Limitations

### Residential Transaction Data

- Data coverage after 2023 is incomplete.
- Future-dated records were identified in the raw data.
- Extreme transaction prices require investigation.
- Repeated source identifiers require further validation.
- The property area field requires official confirmation.
- Floor and building characteristics contain ambiguities.
- City-level analysis may obscure neighborhood differences.
- Recorded transactions may not represent the entire
  Israeli housing market.
- Transaction price changes may reflect changes
  in property composition.

### Economic and Affordability Analysis

- National indicators do not measure city-specific
  economic conditions.
- Average gross wages per employee post are not
  equivalent to household disposable income.
- Aggregate mortgage rates do not represent
  individual mortgage offers.
- Financing simulations use simplified assumptions.
- Savings scenarios exclude living expenses,
  taxes and investment returns.
- Affordability simulations do not establish
  individual borrowing eligibility.
- Statistical associations do not establish causality.

### Predictive Modeling

Machine learning models will be evaluated using
chronological training, validation and test periods.

Economic publication dates, reporting delays and
historical revisions must be evaluated before
economic indicators are incorporated into
predictive models.

Contemporaneous economic observations may not
have been available on the transaction date.

Lagged variables alone do not guarantee the
absence of information leakage.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical analysis |
| PostgreSQL | Relational database |
| SQL | Analytical queries |
| SQLAlchemy | Database connectivity |
| Psycopg2 | PostgreSQL integration |
| PyArrow | Parquet storage |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| Jupyter | Interactive analytical notebooks |
| Tableau | Interactive dashboards |
| Git and GitHub | Version control |
| VS Code | Development environment |

---

## Project Structure

    israel-housing-insights/
    |
    |-- data/
    |   |-- raw/
    |   |-- external/
    |   |-- processed/
    |       |-- checkpoints/
    |       |-- economic_indicators/
    |           |-- master/
    |           |-- specialized/
    |           |-- tableau/
    |           |-- metadata/
    |
    |-- scripts/
    |   |-- 01_inspect_data.py
    |   |-- 02_audit_data.py
    |   |-- 03_validate_data.py
    |   |-- 04_clean_data.py
    |   |-- 05_load_postgres.py
    |   |-- 06_restore_checkpoints.py
    |
    |-- sql/
    |   |-- 01_create_schema.sql
    |   |-- 02_validate_import.sql
    |   |-- 03_create_indexes.sql
    |   |-- 04_create_views.sql
    |   |-- 05_market_analysis.sql
    |
    |-- notebooks/
    |   |-- 01_database_connection.ipynb
    |   |-- 02_data_quality_analysis.ipynb
    |   |-- 03_economic_indicators_analysis.ipynb
    |
    |-- dashboards/
    |   |-- economic_indicators/
    |
    |-- reports/
    |-- models/
    |
    |-- .env.example
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

Raw datasets, processed datasets, external source
files, local reports, virtual environments and
database credentials are maintained locally
and excluded from version control.

---

## Reproducing the Data Pipeline

### 1. Clone the Repository

```bash
git clone https://github.com/msolowes-star/israel-housing-insights.git
cd israel-housing-insights
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

A dedicated Python virtual environment is recommended.

### 3. Acquire Residential Transaction Data

Download the original datasets from the OData
Israel source listed above.

Extract the 20 city Excel files into `data/raw/`.

### 4. Run the Data Preparation Pipeline

```bash
python scripts/01_inspect_data.py
python scripts/02_audit_data.py
python scripts/03_validate_data.py
python scripts/04_clean_data.py
```

### 5. Configure PostgreSQL

Create a PostgreSQL database named
`israel_housing`.

Create a local `.env` file using `.env.example`
as a configuration template.

Execute the database schema creation script.

Load the cleaned residential transaction dataset:

```bash
python scripts/05_load_postgres.py
```

Execute the remaining SQL scripts to validate
the import, create indexes and analytical views,
and perform market analysis.

### 6. Run the Analytical Notebooks

Execute the notebooks in sequence:

1. `01_database_connection.ipynb`
2. `02_data_quality_analysis.ipynb`
3. `03_economic_indicators_analysis.ipynb`

The economic notebook documents source acquisition,
economic transformations, mortgage simulations,
affordability analysis, dataset exports and
independent validation procedures.

External source files must be acquired locally.

Some source acquisition steps require manual
downloads, and historical source revisions may
affect exact reproducibility.

---

## Project Roadmap

- [x] Project scope and research questions
- [x] Development environment setup
- [x] Residential data acquisition
- [x] Initial data inspection
- [x] Data quality audit
- [x] Detailed statistical validation
- [x] Data cleaning and consolidation
- [x] PostgreSQL database development
- [x] SQL market analysis
- [x] Residential exploratory data analysis
- [x] Economic indicators acquisition
- [x] National economic analysis
- [x] Mortgage financing analysis
- [x] Housing affordability modeling
- [x] Economic dataset consolidation
- [x] Independent economic data validation
- [x] Economic executive dashboard
- [ ] Economic and residential data integration
- [ ] Integrated market analysis
- [ ] Feature engineering
- [ ] Machine learning model development
- [ ] Chronological model evaluation
- [ ] Interactive Tableau dashboards
- [ ] Final research report
- [ ] Final project presentation

---

## Acknowledgments

**Developers Institute Data Analytics Bootcamp**

Project guidance and feedback: Ziv Chen

Residential transaction data:

- OData Israel
- Octopus Public Information for Everyone

Economic data:

- Israel Central Bureau of Statistics
- Bank of Israel

## Integrated Feature Engineering

**Status: Completed**

The integrated feature engineering framework consolidates
residential transactions, property characteristics, national
economic indicators and housing affordability measures.

### Final Feature Master Datasets

| Metric | Residential | Refined Apartments |
|---|---:|---:|
| Transactions | 299,939 | 287,146 |
| Original integrated variables | 57 | 62 |
| Engineered features | 106 | 106 |
| Total variables | 163 | 168 |
| Cities | 20 | 20 |
| Analysis years | 9 | 9 |
| Monthly periods | 108 | 108 |

### Engineered Feature Categories

| Category | Features |
|---|---:|
| Temporal and calendar | 18 |
| Nominal and inflation-adjusted prices | 8 |
| Property structural characteristics | 26 |
| Geographic and property segmentation | 16 |
| Economic conditions and policy regimes | 18 |
| Housing affordability | 20 |
| **Total** | **106** |

### Feature Engineering Capabilities

- Calendar and cyclical temporal encoding
- Inflation-adjusted transaction prices
- Structural property eligibility and validation
- Geographic and property segmentation
- Monetary policy regime classification
- Economic condition classification
- Hypothetical mortgage repayment simulations
- Housing affordability indicators
- Analytical population sensitivity assessment
- Predictive feature inventory and leakage screening
- Chronological partition assessment
- Reproducible Parquet exports
- SHA-256 file integrity verification

### Quality Assurance

- 14 documented analytical populations
- 168 unique variables inventoried
- 106 engineered features documented
- 166 historical checkpoint datasets verified
- 9 preliminary predictive feature candidates
- No additional transactions permanently removed
- No missing values imputed
- Original integrated datasets preserved

### Predictive Modeling Safeguards

The analytical feature masters contain descriptive and
target-derived variables that must not be used as
unrestricted machine learning inputs.

The proposed chronological evaluation framework is:

- Training: 2015–2021
- Validation: 2022
- Final model evaluation: 2023

Predictive feature selection, economic publication timing,
missing-value treatment and repeated-record assessment
remain subject to further review.

No predictive features or modeling populations have
been formally approved, and no models have been trained.

### Primary Outputs

Generated analytical datasets are stored locally under:

`data/processed/integrated_market/features/`

The directory contains:

- Final residential and apartment feature masters
- Specialized analytical datasets
- Feature documentation and metadata
- Validation reports
- Persistent feature engineering checkpoints

Large generated datasets are excluded from Git version
control and can be reproduced through the project notebooks.

### Next Stage

Integrated market analysis, including city-level housing
price trends, transaction activity, economic relationships,
monetary policy regimes and housing affordability.

### Integrated Market Aggregation — Completed

The integrated market aggregation stage consolidates residential property transactions and national economic indicators into a validated analytical framework covering 20 Israeli cities and five analytical districts between 2015 and 2023.

**Completed deliverables:**

- City-level monthly and annual market datasets
- Property-type and room-count segmentation
- District-level and combined 20-city market analysis
- Integration of national economic indicators
- Population and sample-size sensitivity analysis
- National housing index comparisons
- Twelve research visualizations exported in PNG and PDF formats
- Ten economically enriched master datasets
- 122 specialized analytical datasets
- Ten Tableau-compatible CSV datasets
- Comprehensive export manifests, variable inventories and recovery metadata

**Validation and reproducibility:**

- 3,027 cumulative project validation checks
- 142 independently verified analytical exports
- 132 historical checkpoint datasets audited
- 38,681 aggregated master observations
- Zero outstanding validation failures

The aggregation framework preserves direct transaction-level medians, distinguishes nominal and inflation-adjusted prices, and documents the limitations of national economic indicators and simulated mortgage affordability measures.

All findings remain descriptive. No causal inference or machine learning training has been performed at this stage.

## Integrated Nominal and Real Housing Price Analysis

**Status: Completed**

The integrated housing price analysis examines nominal and
inflation-adjusted residential property price trends across
20 sampled Israeli cities between 2015 and 2023.

The primary analytical population consists of 287,146 refined
apartment transactions, with additional residential and
property-specific populations used for sensitivity analysis.

### Research Components

- Historical nominal housing price evolution
- Inflation-adjusted housing price trends
- City-level appreciation and price rankings
- Geographic price convergence and divergence
- Property-type and room-segment appreciation
- Matched-population price premium analysis
- Housing price volatility and historical drawdowns
- National CBS housing price index benchmarking
- Executive research synthesis
- Independent analytical export validation

### Key Research Findings

| Indicator | Result |
|---|---:|
| Primary apartment transactions | 287,146 |
| Cities analyzed | 20 |
| Research period | 2015–2023 |
| 2015 nominal median apartment price | NIS 1,450,000 |
| 2023 nominal median apartment price | NIS 2,030,000 |
| Nominal apartment appreciation | 40.00% |
| Real apartment appreciation | 26.40% |
| Annualized real appreciation | 2.97% |
| National real housing index appreciation | 37.47% |
| Four-room apartment real appreciation | 36.68% |
| Highest city real appreciation: Beit Shemesh | 49.38% |
| Lowest city real appreciation: Beer Sheva | -11.22% |
| Cities outperforming national real index | 9 |
| Observed apartment transaction count change | -25.55% |
| Annualized sampled real price volatility | 7.59% |

The results indicate increasing geographic price dispersion
and substantial differences in appreciation across cities
and property segments.

Four-room apartment price trends demonstrate closer alignment
with the national housing price index than the broader
apartment population.

### Analytical Deliverables

| Deliverable | Count |
|---|---:|
| Historical analytical checkpoints | 9 |
| Historical checkpoint datasets | 194 |
| Final checkpoint datasets | 11 |
| Master Parquet datasets | 38 |
| Specialized Parquet datasets | 156 |
| Tableau CSV datasets | 24 |
| Total primary analytical exports | 218 |
| Export variable inventory entries | 3,410 |
| Tableau serialization entries | 599 |
| Visualization files | 130 |
| Documented research findings | 92 |
| Documented research limitations | 102 |
| Executive conclusions | 12 |
| Executive research indicators | 30 |

### Validation and Reproducibility

All 218 primary analytical exports were independently recovered
and verified against their original historical checkpoint
sources.

Final validation included:

- SHA-256 file integrity verification
- Exact Parquet content and schema comparisons
- Independent CSV serialization verification
- Missing-value reconciliation
- Dataset dimension reconciliation
- Variable inventory reconciliation
- Historical checkpoint preservation
- Visualization file integrity verification

Step 143.10 completed 5,225 validation checks with zero
failures, bringing the cumulative reported project validation
count to 13,517.

These checks represent software and data integrity assertions,
not independent statistical hypothesis tests.

### Project Resources

- Notebook: `notebooks/04_integrated_market_analysis.ipynb`
- Visualizations: `dashboards/integrated_market/price_analysis/`
- Processed outputs: `data/processed/integrated_market/price_analysis/`
- Recovery metadata:
  `data/processed/integrated_market/price_analysis/metadata/price_analysis_project_metadata.json`

Processed datasets are maintained locally and excluded from
version control.

### Methodological Considerations

- Transaction medians are not quality-adjusted housing indices.
- Observed transactions do not necessarily represent complete
  market transaction totals.
- Real transaction prices are expressed in constant 2015 NIS.
- Geographic and property comparisons remain subject to
  sample eligibility requirements.
- Descriptive relationships do not establish causality.
- Official CBS reference-period methodology verification
  remains outstanding.
- Complete manual visualization inspection remains outstanding.
- Actual Tableau import and field-type testing remain outstanding.
- Economic indicator publication timing must be verified before
  predictive modeling.

### Next Research Stage

Economic Conditions and Housing Transaction Activity.

Machine learning has not yet been performed.

## Economic Conditions and City-Level Housing Affordability

**Status: Completed**

The final descriptive research phase examines relationships
between economic conditions, observed housing transaction
activity and geographic housing affordability.

### Economic Activity Findings

- Observed apartment transactions peaked at 47,323 in 2021.
- Transaction activity declined by 48.02% between 2021 and 2023.
- All 20 sampled cities experienced declining activity.
- Fixed non-indexed mortgage rates exhibited a Pearson
  correlation of -0.4398 with year-over-year transaction growth.
- CPI-linked mortgage rates exhibited a correlation of -0.4249.
- Policy interest rates exhibited a correlation of -0.2920.
- All 20 cities exhibited negative correlations between
  fixed mortgage rates and transaction growth.
- Negative interest rate relationships were stronger during
  the 2022–2023 calendar regime.

### Housing Affordability Findings

| Indicator | 2015 | 2023 |
|---|---:|---:|
| Median apartment price | NIS 1,450,000 | NIS 2,030,000 |
| Estimated monthly mortgage | NIS 4,939 | NIS 8,330 |
| Estimated down payment | NIS 435,000 | NIS 609,000 |
| Dual-income mortgage burden | 25.74% | 32.37% |
| Down payment savings years | 9.42 | 9.86 |

Estimated mortgage payments increased by 68.68%, compared
with nominal apartment price appreciation of 40%.

Housing financing affordability deteriorated in 19 of the
20 sampled cities.

In 2023, seven cities exhibited median estimated mortgage
burdens exceeding 40% of standardized dual gross income.

Beer Sheva exhibited the lowest estimated mortgage burden
at 13.78%, while Tel Aviv-Yafo exhibited the highest at 59.20%.

### Financing Assumptions

- 70% loan-to-value ratio
- 30% down payment
- 25-year mortgage term
- Fixed non-indexed mortgage interest rates
- National average gross wages
- Dual-income benchmark
- Savings of 20% of gross household income

### Analytical Deliverables

- 22 analytical Parquet datasets
- 13 additional Tableau CSV datasets
- Three consolidated research dashboards
- Consolidated Tableau dataset inventory
- Descriptive research completion metadata

### Methodological Limitations

- Economic correlations do not establish causality.
- Observed transactions may not represent the complete market.
- National economic indicators are shared across cities.
- City affordability comparisons use national wages rather
  than actual local household incomes.
- Mortgage payments are hypothetical financing estimates.
- Selected lag relationships are exploratory.
- Official CBS reference-period verification remains pending.
- Complete manual visualization inspection remains pending.
- Actual Tableau import testing remains pending.

### Research Status

The descriptive research phase is complete.

The next stage focuses on predictive housing price modeling
using chronological training, validation and testing periods,
with explicit controls against target leakage.

## Machine Learning and Predictive Modeling

The predictive modeling phase evaluates the ability of
statistical and machine learning models to estimate
apartment transaction prices using geographic, temporal
and structural property characteristics.

### Modeling Population

- Original refined apartment population: 287,146
- Repeated source identifier exclusions: 406
- Final modeling population: 286,740
- Cities represented: 20
- Predictive features: 10
- Data retention: 99.86%

### Chronological Evaluation Framework

| Population | Period | Transactions |
|---|---|---:|
| Training | 2015–2021 | 225,627 |
| Validation | 2022 | 36,545 |
| Testing | 2023 | 24,568 |

All preprocessing was fitted exclusively on training
data. Model selection was based on validation MAE,
with the 2023 population reserved for final modeling
evaluation.

### Models Evaluated

1. Historical median baseline
2. Multiple linear regression
3. Random forest regression
4. Histogram gradient boosting regression

### Final Model Performance

| Model | Validation MAE (NIS) | Test MAE (NIS) | Test R² |
|---|---:|---:|---:|
| Historical median baseline | 719,642 | 816,391 | 0.2600 |
| Linear regression | 590,689 | 616,649 | 0.4174 |
| Random forest | 578,832 | 654,964 | 0.4858 |
| Histogram gradient boosting | 565,739 | 637,570 | 0.5050 |

Histogram gradient boosting was selected based on
its superior validation MAE.

Although linear regression achieved the lowest test
MAE, the original validation-based model selection
was preserved to maintain methodological integrity.

### Selected Model Results

- Test MAE: NIS 637,570
- Test RMSE: NIS 1,172,428
- Test R-squared: 0.5050
- Test MAPE: 34.27%
- MAE improvement over historical baseline: 21.90%
- Predictions within 10% of actual prices: 20.86%
- Predictions within 20% of actual prices: 47.97%
- Predictions within 30% of actual prices: 73.11%

### Key Predictive Findings

- City and room count were the dominant predictive
  features according to permutation importance.
- Building age was the third most important feature.
- All four models outperformed or established the
  historical baseline benchmark, with the three
  regression models achieving lower test MAE.
- Linear regression demonstrated the smallest
  deterioration between validation and test periods.
- The selected model underestimated transaction
  prices on average across all 20 cities.
- Beer Sheva exhibited the lowest absolute prediction
  error, while Tel Aviv-Yafo exhibited the highest.
- Modiin-Maccabim-Reut exhibited the lowest mean
  absolute percentage error.
- Prediction errors were particularly substantial
  for apartments priced above NIS 5 million.

### Methodological Limitations

- City-level features do not capture neighborhood
  or street-level property differences.
- The unverified candidate property area field
  was excluded from the primary predictive models.
- Economic indicators were excluded because
  historical publication timing and data vintages
  were not verified.
- Tree-based models have limited ability to
  extrapolate future temporal trends.
- Structural property characteristics contain
  missing and potentially inaccurate source values.
- Permutation importance measures predictive
  contribution rather than causal influence.
- Sale year was constant within the 2022 permutation
  importance sample.
- The historical baseline pools transactions from
  2015–2021 and may understate recent appreciation.
- Extensive hyperparameter optimization was not
  performed.
- The 2023 period was previously examined
  descriptively but excluded from model fitting
  and model selection.

The models demonstrate research-level predictive
potential but are not sufficiently validated for
commercial property valuation.

### Machine Learning Outputs

- Four trained model artifacts
- Selected model recovery verification
- Chronological modeling datasets
- Validation and test performance comparisons
- Transaction-level prediction results
- Permutation feature importance
- Geographic and price-segment error analysis
- Three machine learning visualization dashboards
- Fourteen Tableau-ready machine learning datasets

### Notebook

`notebooks/05_predictive_modeling.ipynb`

### Visualizations

`dashboards/machine_learning/`

### Project Dataset Inventory

The completed descriptive and predictive research
provides 77 Tableau-ready datasets across six
analytical research areas.

Actual Tableau import and interactive dashboard
testing remain part of the visualization phase.
