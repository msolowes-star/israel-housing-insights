
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = PROJECT_ROOT / "data" / "raw"
REPORTS = PROJECT_ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

files = sorted(RAW_DATA.rglob("*.xlsx"))
frames = []

# Load relevant columns from each city
for file in files:
    print(f"Loading: {file.name}", flush=True)

    df = pd.read_excel(
        file,
        usecols=[
            "DEALDATETIME",
            "DEALAMOUNT",
            "DEALNATURE",
            "DEALNATUREDESCRIPTION",
            "ASSETROOMNUM",
            "KEYVALUE",
            "city_name"
        ]
    )

    frames.append(df)

# Combine all city files
data = pd.concat(frames, ignore_index=True)

# Convert dates
data["sale_date"] = pd.to_datetime(
    data["DEALDATETIME"],
    errors="coerce"
)

data["sale_year"] = data["sale_date"].dt.year

# Convert prices
data["price"] = pd.to_numeric(
    data["DEALAMOUNT"]
    .astype(str)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# Convert potential property size
data["area_candidate"] = pd.to_numeric(
    data["DEALNATURE"],
    errors="coerce"
)

# Convert room counts
data["rooms"] = pd.to_numeric(
    data["ASSETROOMNUM"],
    errors="coerce"
)

print("\nTOTAL RECORDS")
print(f"{len(data):,}")

# Annual transaction counts by city
coverage = pd.crosstab(
    data["city_name"],
    data["sale_year"]
)

print("\nANNUAL TRANSACTIONS BY CITY")
print(coverage.to_string())

coverage.to_csv(
    REPORTS / "annual_city_coverage.csv",
    encoding="utf-8-sig"
)

# Total annual transaction counts
print("\nTOTAL TRANSACTIONS BY YEAR")
print(data["sale_year"].value_counts().sort_index())

# Future dates
today = pd.Timestamp.today().normalize()

future = data[data["sale_date"] > today]

print("\nFUTURE TRANSACTIONS")
print(f"Total: {len(future):,}")
print(future["city_name"].value_counts())

# Numeric field distributions
print("\nPRICE, AREA AND ROOM STATISTICS")

statistics = data[
    ["price", "area_candidate", "rooms"]
].describe(
    percentiles=[0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99]
)

print(statistics.to_string())

statistics.to_csv(
    REPORTS / "numeric_statistics.csv"
)

# Investigate unusual values
print("\nPOTENTIAL DATA QUALITY ISSUES")

print("Prices <= 0:", (data["price"] <= 0).sum())
print("Prices below 50,000:", (data["price"] < 50000).sum())
print("Prices above 50 million:", (data["price"] > 50000000).sum())

print("Area candidate <= 0:", (data["area_candidate"] <= 0).sum())
print("Area candidate below 15:", (data["area_candidate"] < 15).sum())
print("Area candidate above 500:", (data["area_candidate"] > 500).sum())

print("Rooms <= 0:", (data["rooms"] <= 0).sum())
print("Rooms above 15:", (data["rooms"] > 15).sum())

# Check transaction identifiers
print("\nTRANSACTION IDENTIFIERS")
print("Missing IDs:", data["KEYVALUE"].isna().sum())
print("Unique IDs:", data["KEYVALUE"].nunique())
print(
    "Repeated non-null IDs:",
    data["KEYVALUE"].dropna().duplicated().sum()
)

# Standard apartment statistics
apartments = data[
    data["DEALNATUREDESCRIPTION"] == "דירה בבית קומות"
]

print("\nSTANDARD APARTMENT STATISTICS")
print(
    apartments[
        ["price", "area_candidate", "rooms"]
    ].describe(
        percentiles=[0.01, 0.05, 0.5, 0.95, 0.99]
    ).to_string()
)

print("\nValidation completed successfully.")
