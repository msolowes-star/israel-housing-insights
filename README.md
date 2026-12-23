# Israeli Real Estate Market Analysis

**Housing prices, transaction activity, affordability and predictive modeling | 2015–2023**

**Author:** Moshe Soloweszyk  
**Program:** Developers Institute — Data Analytics Bootcamp

## Project overview

How has the Israeli housing market changed, how affordable is housing across different cities, and how accurately can apartment sale prices be estimated from property characteristics?

This end-to-end data analytics project integrates residential real estate transactions from 20 Israeli cities with economic indicators from the Israel Central Bureau of Statistics (CBS) and the Bank of Israel (BOI). It combines Python data processing, PostgreSQL and SQL analysis, inflation-adjusted price research, mortgage affordability simulations, chronological machine learning evaluation, and interactive Tableau dashboards.

The primary analytical population covers **287,146 refined apartment transactions** across nine years. Comparisons describe the sampled market, rather than all transactions in Israel.

**[Explore the interactive Tableau dashboards](https://public.tableau.com/app/profile/moshe.soloweszyk/viz/Israeli_Real_Estate_Market_Analysis/04-MachineLearningAnalysis?publish=yes)** · **[Download the packaged Tableau workbook](dashboards/tableau/Israeli_Real_Estate_Market_Analysis.twbx)** · **[View the analytical notebooks](notebooks/)**

## Executive summary

| Key indicator | Finding |
|---|---:|
| Raw transaction records examined | 712,959 |
| Cities analyzed | 20 |
| Primary refined apartment population | 287,146 |
| Nominal median apartment price growth, 2015–2023 | **+40.0%** |
| Inflation-adjusted median price growth, 2015–2023 | **+26.4%** |
| Observed transaction activity, 2021–2023 | **−48.0%** |
| Simulated median monthly mortgage payment growth, 2015–2023 | **+68.7%** |
| Cities with increased simulated mortgage burden | 19 of 20 |
| Selected model test MAE improvement over historical baseline | **21.9%** |
| Interactive Tableau dashboards | 4 |

The sampled apartment market experienced substantial price growth despite declining transaction activity after 2021. Financing costs rose faster than prices, and affordability deteriorated in nearly every sampled city under consistent mortgage and income assumptions. Machine learning improved on a historical median benchmark, but substantial prediction errors and temporal bias limit its suitability for individual property valuation.

## Interactive dashboards

The final Tableau Public workbook contains four dashboards. Use the tabs within the published workbook to navigate between them.

| Dashboard | Research question |
|---|---|
| **01 — Market Overview** | How have housing prices and observed transaction activity evolved over time? |
| **02 — Geographic Analysis** | Which sampled cities are the most expensive, and which experienced the greatest price growth? |
| **03 — Economic & Affordability Analysis** | How did financing conditions, prices and wages relate to housing activity and simulated affordability? |
| **04 — Machine Learning Analysis** | How accurately can apartment sale prices be estimated using available property characteristics? |

**Interactivity:** In Geographic Analysis, select a city in the median-price chart to filter the corresponding price-growth chart. Clear the selection to return to the full comparison.

- [Open the published interactive workbook](https://public.tableau.com/app/profile/moshe.soloweszyk/viz/Israeli_Real_Estate_Market_Analysis/04-MachineLearningAnalysis?publish=yes)
- [Packaged Tableau workbook (.twbx)](dashboards/tableau/Israeli_Real_Estate_Market_Analysis.twbx)

### Additional research visualization

The national affordability executive dashboard, developed during the economic indicators phase, provides a complementary analysis of national prices, wages, mortgage costs and financing scenarios.

![Housing Affordability Executive Dashboard](dashboards/economic_indicators/housing_affordability_executive_dashboard.png)

[View the executive dashboard as a PDF](dashboards/economic_indicators/housing_affordability_executive_dashboard.pdf)

## Research objectives

1. Establish a reliable historical residential property dataset and reusable analytical pipeline.
2. Measure nominal and inflation-adjusted apartment price changes.
3. Compare housing prices, appreciation and affordability across sampled cities and property segments.
4. Examine transaction activity alongside inflation, wages, interest rates and mortgage financing conditions.
5. Evaluate price prediction models using chronological data partitions and controls against target leakage.
6. Communicate findings through interactive dashboards accessible to non-technical users.

Potential users include prospective homebuyers, real estate professionals, housing-market researchers, policy analysts and data analysts. The project supports historical comparison and research; it is not a personalized financing or property-valuation tool.

## Dataset and data sources

### Transaction populations

| Processing or analysis stage | Records |
|---|---:|
| Original transaction records | 712,959 |
| Records within the 2015–2023 analytical period | 330,746 |
| Cleaned residential transactions | 299,939 |
| Apartments in the cleaned residential dataset | 288,060 |
| Houses in the cleaned residential dataset | 11,879 |
| Primary refined apartment population (P03) | 287,146 |
| Final eligible modeling population | 286,740 |

The raw dataset spans a broader period and contains anomalies, including future-dated records. Analysis is restricted to 2015–2023 because coverage after 2023 is incomplete. Different analytical populations are retained for different research questions; the counts are not interchangeable.

### Geographic coverage

| | | | |
|---|---|---|---|
| Jerusalem | Tel Aviv-Yafo | Haifa | Beer Sheva |
| Petah Tikva | Netanya | Ashdod | Rishon LeZion |
| Ramat Gan | Holon | Ashkelon | Bat Yam |
| Rehovot | Bnei Brak | Hadera | Beit Shemesh |
| Herzliya | Modiin-Maccabim-Reut | Kfar Saba | Raanana |

### Economic datasets

| Dataset | Period | Observations | Variables |
|---|---|---:|---:|
| Historical monthly | 2014–2023 | 120 | 92 |
| Analytical monthly | 2015–2023 | 108 | 92 |
| Historical annual | 2014–2023 | 10 | 46 |
| Analytical annual | 2015–2023 | 9 | 46 |

The 2014 observations support historical and lagged calculations. The consolidated analytical economic masters had no missing values after their documented preparation and validation.

### Source register

| Source | Data used |
|---|---|
| [OData Israel — Israeli Real Estate Transactions](https://odata.org.il/he/dataset/nadlan) | City-level residential transaction records, accessed through 20 Excel files; publisher: Octopus Public Information for Everyone |
| [Israel Central Bureau of Statistics (CBS)](https://www.cbs.gov.il/) | Consumer Price Index (CPI), national housing price index and wage statistics |
| [Bank of Israel (BOI)](https://www.boi.org.il/) | Policy interest rates, wage series and CPI-linked / non-indexed mortgage rates |

The OData source API metadata indicated a Creative Commons Attribution license. Original provenance, applicable source terms and certain field definitions remain subject to verification. Raw source files and available economic source metadata are maintained locally; users reproducing the project should obtain the data directly and confirm applicable terms.

## Analytical workflow

| Stage | Approach |
|---|---|
| Acquire and inspect | Consolidate 20 Excel files and economic source series; audit dates, types, missing values and outliers |
| Clean and validate | Standardize column names, map Hebrew geographic labels, classify residential properties, flag data-quality issues and retain original sources |
| Store and query | Load the residential master into PostgreSQL; develop indexed SQL tables, views and reusable queries |
| Explore | Analyze transaction activity, apartment characteristics, historical prices, geographic differences and economic indicators |
| Integrate and engineer | Join national economic series to the transaction data; derive real prices, property features, financing scenarios and geographic aggregations |
| Model | Apply an explicit predictor allowlist, chronological training/validation/test periods, training-only preprocessing and model comparison |
| Present | Export analytical datasets; publish four interactive Tableau dashboards and prepare a Demo Day presentation |

### PostgreSQL and SQL

The cleaned residential master was loaded into a PostgreSQL 18 database named `israel_housing`.

| Database component | Result |
|---|---:|
| Residential transaction records | 299,939 |
| Property types | 13 |
| Table columns | 29 |
| Indexes | 11 |
| Analytical views | 7 |

SQL analysis uses common table expressions, window functions, ranking, LAG, conditional aggregation, percentile-based medians, year-over-year changes, compound annual growth rates, and composite/partial indexes. Filtered views leave the underlying data unchanged.

### Integrated feature engineering and aggregation

The final integrated masters contain 163 residential and 168 apartment variables, including 106 engineered features in six categories:

- Temporal and calendar features
- Nominal and inflation-adjusted prices
- Structural property characteristics
- Geographic and property segmentation
- Economic conditions and monetary policy regimes
- Housing affordability

Aggregations cover monthly and annual observations for 20 cities, five analytical districts and the combined sampled market. Property type and room-segment comparisons are supported. Direct transaction-level medians are used rather than averaging city medians. Population and sample-size sensitivity checks document how alternative analytical choices affect interpretations.

The descriptive feature masters contain target-derived and contemporaneous economic fields. They are not unrestricted machine learning inputs.

## Key research findings

### 1. Nominal and real housing price trends

| Indicator (P03 refined apartments) | 2015 | 2023 | Change |
|---|---:|---:|---:|
| Nominal median price | NIS 1,450,000 | NIS 2,030,000 | +40.00% |
| Real median price (constant 2015 NIS) | NIS 1,447,088 | NIS 1,829,096 | +26.40% |
| Observed transactions | 33,043 | 24,600 | −25.55% |

The sampled nominal median price increased in each annual observation, while real appreciation was slower after inflation adjustment. Four-room apartments recorded **36.68% real appreciation**, compared with **26.40%** for the broader refined apartment population.

The national CBS benchmark recorded 52.90% nominal and 37.47% real appreciation. Its real growth exceeded the sampled apartment median's growth by 11.07 percentage points. The median-price series and the national housing index have different coverage and methodologies; they should not be treated as equivalent price measures.

### 2. Geographic variation

| Selected city | 2023 median nominal apartment price | Nominal growth, 2015–2023 |
|---|---:|---:|
| Tel Aviv-Yafo | NIS 3,730,000 | +63.6% |
| Herzliya | NIS 3,195,000 | +55.9% |
| Beit Shemesh | NIS 2,070,000 | +64.3% |
| Haifa | NIS 1,300,000 | +27.5% |
| Beer Sheva | NIS 865,000 | −1.7% |

Tel Aviv-Yafo's 2023 median price was approximately **4.3 times** that of Beer Sheva. Beit Shemesh recorded the highest real appreciation among the sampled cities (49.38%), while Beer Sheva recorded the lowest (−11.22%). Nine cities exceeded the national real-index growth benchmark.

### 3. Economic conditions and observed transaction activity

- Observed transactions peaked at **47,323 in 2021**, falling to **24,600 in 2023** (−48.02%).
- All 20 sampled cities recorded lower observed transaction activity in 2023 than in 2021.
- June had the highest descriptive seasonal activity index; October had the lowest.
- Negative interest-rate correlations were stronger in the 2022–2023 calendar regime than in 2015–2021.

| Economic indicator | Pearson correlation with monthly year-over-year transaction growth |
|---|---:|
| Fixed non-indexed mortgage rate | −0.4398 |
| CPI-linked mortgage rate | −0.4249 |
| Monetary policy interest rate | −0.2920 |

All 20 sampled cities exhibited negative correlations between fixed non-indexed mortgage rates and year-over-year transaction growth. These are descriptive associations, not estimates of causal effects.

### 4. Housing affordability and mortgage financing

| Combined-market simulated indicator | 2015 | 2023 |
|---|---:|---:|
| Median apartment price | NIS 1,450,000 | NIS 2,030,000 |
| Estimated monthly mortgage payment | NIS 4,939 | NIS 8,330 |
| Estimated down payment | NIS 435,000 | NIS 609,000 |
| Mortgage burden relative to standardized dual gross income | 25.74% | 32.37% |
| Down payment savings period (years) | 9.42 | 9.86 |

Modeled mortgage payments rose **68.68%**, exceeding the 40% nominal median apartment price increase. The dual-income mortgage burden increased by **6.63 percentage points**, and 19 of 20 cities experienced an increase in simulated mortgage burden.

In 2023, the lowest simulated burden was in Beer Sheva (13.78%) and the highest in Tel Aviv-Yafo (59.20%). Seven cities exceeded 40% of the standardized dual gross income benchmark.

**Simulation assumptions:** 30% down payment, 70% loan-to-value ratio, 25-year mortgage term, fixed non-indexed mortgage rates, two national-average gross wages and savings equal to 20% of gross household income. These are hypothetical financing scenarios, not actual mortgage offers or city-specific household incomes.

A separate national benchmark used a NIS 1.5 million starting property value indexed to the national housing price index. The corresponding modeled mortgage payment increased from NIS 5,138 to NIS 9,406 (+83.06%). A Shapley-style decomposition allocated the change in the modeled repayment-to-income ratio among price, interest rate and wage changes. This is mathematical attribution within a specified simulation, not causal estimation.

## Machine learning and predictive evaluation

### Modeling data and predictors

Starting with 287,146 refined apartment transactions, 406 records with repeated source identifiers were excluded, leaving **286,740 eligible modeling records**. The target is the nominal recorded apartment sale price in NIS.

Ten predictors available in the selected modeling dataset were used:

| Numerical | Categorical |
|---|---|
| Sale year | City |
| Rooms | Property type |
| Building age | Sale month |
| Building floors | Floor category |
| Floor number | Multilevel property flag |

Property area was excluded because its source definition had not been verified. Economic indicators were excluded from the predictive models because their historical publication timing and data vintages had not been verified. Target-derived features were excluded by an explicit allowlist.

### Chronological evaluation

| Partition | Period | Records |
|---|---|---:|
| Training | 2015–2021 | 225,627 |
| Validation | 2022 | 36,545 |
| Testing | 2023 | 24,568 |
| **Total** | **2015–2023** | **286,740** |

Preprocessing was fitted exclusively on the training data. Model selection used validation mean absolute error (MAE), before test predictions were generated. The 2023 period was previously studied descriptively, but was excluded from model fitting and selection.

### Model comparison

| Model | Validation MAE (NIS) | Test MAE (NIS) | Test R² |
|---|---:|---:|---:|
| Historical median baseline | 719,642 | 816,391 | 0.2600 |
| Linear regression | 590,689 | **616,649** | 0.4174 |
| Random forest regression | 578,832 | 654,964 | 0.4858 |
| **Histogram gradient boosting (selected)** | **565,739** | **637,570** | **0.5050** |

Histogram gradient boosting achieved the lowest 2022 validation MAE and was therefore selected before 2023 test evaluation. Linear regression subsequently achieved the lowest test MAE. The original validation-based selection was preserved rather than selecting a model retrospectively using the test set.

### Selected model: 2023 test results

| Metric | Result |
|---|---:|
| Mean absolute error (MAE) | NIS 637,570 |
| Root mean squared error (RMSE) | NIS 1,172,428 |
| R² | 0.5050 |
| Mean absolute percentage error (MAPE) | 34.27% |
| MAE improvement over historical median baseline | 21.90% |
| Mean prediction bias (prediction minus actual) | NIS −417,643 |
| Predictions within 10% of actual price | 20.86% |
| Predictions within 20% of actual price | 47.97% |
| Predictions within 30% of actual price | 73.11% |

Permutation importance on the validation sample identified city, room count and building age as the three most influential measured predictors. The selected model underestimated prices on average in all 20 cities, with particularly large absolute errors for apartments priced above NIS 5 million. Tree-based models' limited extrapolation and missing neighborhood-level features remain important limitations.

**The models demonstrate research-level predictive potential but are not sufficiently validated for commercial property appraisal.**

## Quality assurance and research deliverables

The project uses persistent checkpoints, source preservation, reproducible Parquet exports, CSV serialization, schema and observation-key checks, variable inventories, file manifests, SHA-256 checksums and independent disk-based reload verification.

| Milestone | Reported quality assurance and exports |
|---|---|
| Consolidated economic indicators | 3,055 checks passed; 97 economic data files reloaded and checksum-verified |
| Integrated market aggregation | 142 independently verified analytical exports; 132 historical checkpoint datasets audited; 3,027 cumulative validation checks at completion |
| Nominal and real price research | 218 independently verified primary exports; 5,225 final-stage checks passed; 13,517 cumulative validation checks at Step 143.10 |
| Economic activity and city affordability | 22 analytical Parquet datasets, 13 additional Tableau CSV exports and three consolidated research dashboards |
| Predictive modeling | Four model artifacts, chronological evaluation, comparison metrics, permutation importance, geographic and segment-level error analysis |
| Final Tableau preparation | **77 Tableau-ready datasets across six research areas**; four published interactive dashboards |

Reported validation milestones overlap and should **not** be added together. These checks assess data/software integrity and reproducibility, not independent statistical hypothesis tests or proof of causal findings.

Most generated datasets, model artifacts, source files and local checkpoints are deliberately excluded from version control. The repository contains the analytical code/notebooks and packaged Tableau deliverable; local artifacts are produced by the documented workflows.

## Limitations and future improvements

- **Coverage:** Observed transactions may not represent the complete Israeli housing market. The study is limited to 20 sampled cities and the 2015–2023 reporting window.
- **Property mix:** Transaction medians are not quality-adjusted housing indices; changes in the types of properties sold can influence comparisons.
- **Source quality:** Raw data contains extreme prices, repeated identifiers and incomplete or ambiguous structural information. The property area definition needs official confirmation.
- **Geographic resolution:** City-level characteristics omit neighborhood, street and detailed property differences.
- **Economic analysis:** National indicators are shared across cities. Correlations and exploratory lag relationships do not establish causality. Official CBS index reference-period methodology remains subject to verification.
- **Affordability:** Average gross wages do not represent disposable household income; hypothetical mortgage terms exclude individual borrowing eligibility, expenses and taxes.
- **Prediction:** Model error, systematic underprediction, limited temporal extrapolation and the lack of verified economic publication timing restrict real-world deployment. Extensive hyperparameter optimization and independent future-period validation were not performed.

Future work should prioritize confirmed recent transaction coverage, verified property area and more granular geographic features, a documented real-time economic data availability process, model calibration and testing on a new chronological holdout. A full manual review of the generated research visualization portfolio can complement the existing export checks.

## Project structure

```text
israel-housing-insights/
├── data/                         # Local source and generated data
│   ├── raw/
│   ├── external/
│   └── processed/
│       ├── checkpoints/
│       ├── economic_indicators/
│       └── integrated_market/
├── scripts/                      # Data preparation and checkpoint recovery
│   ├── 01_inspect_data.py
│   ├── 02_audit_data.py
│   ├── 03_validate_data.py
│   ├── 04_clean_data.py
│   ├── 05_load_postgres.py
│   └── 06_restore_checkpoints.py
├── sql/                          # Database schema, validation, indexes, views
│   ├── 01_create_schema.sql
│   ├── 02_validate_import.sql
│   ├── 03_create_indexes.sql
│   ├── 04_create_views.sql
│   └── 05_market_analysis.sql
├── notebooks/
│   ├── 01_database_connection.ipynb
│   ├── 02_data_quality_analysis.ipynb
│   ├── 03_economic_indicators_analysis.ipynb
│   ├── 04_integrated_market_analysis.ipynb
│   └── 05_predictive_modeling.ipynb
├── dashboards/
│   ├── economic_indicators/
│   ├── integrated_market/
│   ├── machine_learning/
│   └── tableau/
│       └── Israeli_Real_Estate_Market_Analysis.twbx
├── reports/
├── models/
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

The structure includes local-only directories; not every directory or generated artifact will appear in a fresh clone.

### Analytical notebooks

| Notebook | Purpose |
|---|---|
| [01_database_connection.ipynb](notebooks/01_database_connection.ipynb) | PostgreSQL connectivity and data access |
| [02_data_quality_analysis.ipynb](notebooks/02_data_quality_analysis.ipynb) | Data quality and exploratory housing analysis |
| [03_economic_indicators_analysis.ipynb](notebooks/03_economic_indicators_analysis.ipynb) | Economic indicators, mortgage financing and national affordability research |
| [04_integrated_market_analysis.ipynb](notebooks/04_integrated_market_analysis.ipynb) | Feature engineering, aggregation, nominal and real prices, geographic research, economic activity and city affordability |
| [05_predictive_modeling.ipynb](notebooks/05_predictive_modeling.ipynb) | Chronological model preparation, baseline and regression models, final evaluation and interpretation |

## Technology stack

| Category | Tools |
|---|---|
| Data analysis and feature engineering | Python, pandas, NumPy |
| Database and SQL | PostgreSQL, SQLAlchemy, Psycopg2, SQL |
| Data formats | Excel, CSV, Parquet (PyArrow) |
| Visualization | Matplotlib, Seaborn, Tableau Public |
| Machine learning | scikit-learn, Joblib |
| Development and version control | Jupyter, VS Code, Git, GitHub |

## Reproducing the data pipeline

### 1. Clone the repository and install dependencies

```bash
git clone https://github.com/msolowes-star/israel-housing-insights.git
cd israel-housing-insights
python -m venv .venv
```

Activate the virtual environment using the appropriate command for your operating system, then run:

```bash
python -m pip install -r requirements.txt
```

### 2. Obtain the source data

Download the residential transaction dataset from OData Israel and place the 20 city Excel files in `data/raw/`. Obtain the historical CBS and Bank of Israel economic series using the source acquisition procedures documented in the economic indicators notebook; place external files in the documented local paths.

### 3. Inspect, audit, validate and clean

```bash
python scripts/01_inspect_data.py
python scripts/02_audit_data.py
python scripts/03_validate_data.py
python scripts/04_clean_data.py
```

### 4. Configure PostgreSQL

Create the PostgreSQL database `israel_housing` and a local `.env` using `.env.example` as the configuration template. Do not commit credentials.

Execute `sql/01_create_schema.sql` against the database, then load the cleaned data:

```bash
python scripts/05_load_postgres.py
```

Execute the remaining SQL scripts in order to validate the import, build indexes and views, and perform exploratory market analysis.

### 5. Execute the notebooks in sequence

Run notebooks 01 through 05 in the order listed above. The notebooks contain the data preparation, transformation, analysis, export and model-evaluation procedures. Checkpoint and recovery metadata support restarting analysis stages without changing source datasets. Run the earlier prerequisite stages if the required checkpoints are absent.

Some source acquisition steps require manual downloads. Historical data revisions and package versions can affect exact reproduction. A fresh clone does not include the raw data, processed checkpoints or local trained models, and this README does not claim a one-command rebuild.

### 6. Explore the results

Open the [published Tableau Public workbook](https://public.tableau.com/app/profile/moshe.soloweszyk/viz/Israeli_Real_Estate_Market_Analysis/04-MachineLearningAnalysis?publish=yes) directly in a browser, or open the [packaged workbook](dashboards/tableau/Israeli_Real_Estate_Market_Analysis.twbx) with Tableau. The public workbook is the simplest way to explore the findings without recreating the data pipeline.

## Project status

- [x] Project scope, data acquisition and quality audit
- [x] Residential data cleaning and PostgreSQL database development
- [x] SQL exploratory analysis
- [x] Economic indicators and mortgage affordability research
- [x] Economic/residential integration and feature engineering
- [x] Geographic aggregation and nominal/real price research
- [x] Economic conditions, transaction activity and city-level affordability
- [x] Predictive modeling, chronological evaluation and interpretation
- [x] Final interactive Tableau dashboards published
- [x] Demo Day PowerPoint presentation prepared

The core analytical and visualization work is complete. Remaining enhancements are identified in the limitations and future improvements section.

## Acknowledgments

**Developers Institute Data Analytics Bootcamp**  
Project guidance and feedback: Ziv Chen

Data sources: OData Israel / Octopus Public Information for Everyone, Israel Central Bureau of Statistics, and Bank of Israel.

---

*This project was developed for educational and portfolio purposes. Findings describe the observed historical sample and specified financing scenarios. Correlations and feature importance do not establish causality, and the predictive models are not intended for production property valuation.*
