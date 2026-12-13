
import pandas as pd
from pathlib import Path

# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DATA = PROJECT_ROOT / "data" / "raw"
PROCESSED = PROJECT_ROOT / "data" / "processed"
REPORTS = PROJECT_ROOT / "reports"

PROCESSED.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)

START_YEAR = 2015
END_YEAR = 2023

# ==================================================
# 2. CITY NAME MAPPING
# ==================================================

CITY_MAP = {
    "תל אביב -יפו": "Tel Aviv-Yafo",
    "בית שמש": "Beit Shemesh",
    "מודיעין-מכבים-רעות": "Modiin-Maccabim-Reut",
    "רעננה": "Raanana",
    "כפר סבא": "Kfar Saba",
    "חדרה": "Hadera",
    "הרצלייה": "Herzliya",
    "אשקלון": "Ashkelon",
    "רחובות": "Rehovot",
    "בני ברק": "Bnei Brak",
    "בת ים": "Bat Yam",
    "אשדוד": "Ashdod",
    "חולון": "Holon",
    "רמת גן": "Ramat Gan",
    "ראשון לציון": "Rishon LeZion",
    "באר שבע": "Beer Sheva",
    "נתניה": "Netanya",
    "פתח תקווה": "Petah Tikva",
    "חיפה": "Haifa",
    "ירושלים": "Jerusalem"
}

# ==================================================
# 3. RESIDENTIAL PROPERTY MAPPING
# ==================================================

PROPERTY_MAP = {
    "דירה בבית קומות": "Standard Apartment",
    "דירה": "Apartment",
    "דירת גן": "Garden Apartment",
    "דירת גג": "Rooftop Apartment",
    "דירת גג (פנטהאוז)": "Penthouse",
    "מיני פנטהאוז": "Mini Penthouse",
    "דופלקס": "Duplex",
    "קוטג' דו משפחתי": "Semi-Detached House",
    "קוטג' חד משפחתי": "Detached Cottage",
    "בית בודד": "Detached House",
    "קוטג' טורי": "Townhouse",
    "חד משפחתי (וילה)": "Villa",
    "בית פרטי": "Private House"
}

APARTMENT_TYPES = [
    "Standard Apartment",
    "Apartment",
    "Garden Apartment",
    "Rooftop Apartment",
    "Penthouse",
    "Mini Penthouse",
    "Duplex"
]

# ==================================================
# 4. LOAD ALL EXCEL FILES
# ==================================================

files = sorted(RAW_DATA.rglob("*.xlsx"))

if not files:
    raise FileNotFoundError("No Excel files found.")

frames = []

for file in files:
    print(f"Loading: {file.name}", flush=True)

    df = pd.read_excel(
        file,
        dtype={"KEYVALUE": "string"}
    )

    df["source_file"] = file.name
    frames.append(df)

data = pd.concat(frames, ignore_index=True)

del frames

original_count = len(data)

print(f"\nOriginal records: {original_count:,}")

# ==================================================
# 5. REMOVE EXACT DUPLICATES
# ==================================================

original_columns = [
    col for col in data.columns
    if col != "source_file"
]

data = data.drop_duplicates(
    subset=original_columns
).copy()

after_duplicates = len(data)

print(
    "Exact duplicates removed:",
    original_count - after_duplicates
)

# ==================================================
# 6. RENAME COLUMNS
# ==================================================

data = data.rename(columns={
    "DEALDATETIME": "sale_date",
    "FULLADRESS": "full_address",
    "DISPLAYADRESS": "address",
    "GUSH": "cadastral_id",
    "DEALNATUREDESCRIPTION": "property_type_he",
    "ASSETROOMNUM": "rooms",
    "FLOORNO": "floor_original",
    "DEALNATURE": "area_candidate",
    "DEALAMOUNT": "sale_price",
    "BUILDINGYEAR": "building_year",
    "BUILDINGFLOORS": "building_floors",
    "KEYVALUE": "transaction_id",
    "city_name": "city_he",
    "POLYGON_ID": "polygon_id"
})

# ==================================================
# 7. STANDARDIZE DATES
# ==================================================

data["sale_date"] = pd.to_datetime(
    data["sale_date"],
    errors="coerce"
)

data["sale_year"] = data["sale_date"].dt.year
data["sale_month"] = data["sale_date"].dt.month
data["sale_quarter"] = data["sale_date"].dt.quarter

# ==================================================
# 8. STANDARDIZE NUMERIC FIELDS
# ==================================================

data["sale_price"] = pd.to_numeric(
    data["sale_price"]
    .astype("string")
    .str.replace(",", "", regex=False),
    errors="coerce"
)

numeric_columns = [
    "area_candidate",
    "rooms",
    "building_year",
    "building_floors"
]

for column in numeric_columns:
    data[column] = pd.to_numeric(
        data[column],
        errors="coerce"
    )

# ==================================================
# 9. STANDARDIZE CITY AND PROPERTY TYPES
# ==================================================

data["city_he"] = (
    data["city_he"].astype("string").str.strip()
)

data["property_type_he"] = (
    data["property_type_he"]
    .astype("string")
    .str.strip()
)

data["city"] = data["city_he"].map(CITY_MAP)

data["property_type"] = (
    data["property_type_he"].map(PROPERTY_MAP)
)

print("\nUnmapped city names:")

print(
    data.loc[
        data["city"].isna(),
        "city_he"
    ].value_counts()
)

# ==================================================
# 10. FILTER ANALYSIS PERIOD
# ==================================================

data = data[
    data["sale_year"].between(
        START_YEAR,
        END_YEAR
    )
].copy()

after_date_filter = len(data)

print(
    f"\nRecords within {START_YEAR}-{END_YEAR}: "
    f"{after_date_filter:,}"
)

# ==================================================
# 11. FILTER RESIDENTIAL PROPERTIES
# ==================================================

data = data[
    data["property_type"].notna()
].copy()

after_residential_filter = len(data)

data["property_category"] = "House"

data.loc[
    data["property_type"].isin(APARTMENT_TYPES),
    "property_category"
] = "Apartment"

print(
    f"Residential records: "
    f"{after_residential_filter:,}"
)

# ==================================================
# 12. VALIDATE TRANSACTION PRICES
# ==================================================

data = data[
    data["sale_price"].notna()
    & (data["sale_price"] > 0)
].copy()

after_price_filter = len(data)

# ==================================================
# 13. FLAG POTENTIAL DATA QUALITY ISSUES
# ==================================================

data["price_outlier_flag"] = (
    (data["sale_price"] < 50000)
    | (data["sale_price"] > 50000000)
)

data["area_outlier_flag"] = (
    (data["area_candidate"] < 20)
    | (data["area_candidate"] > 500)
)

data["rooms_outlier_flag"] = (
    (data["rooms"] < 1)
    | (data["rooms"] > 15)
)

data["missing_area_flag"] = (
    data["area_candidate"].isna()
)

data["missing_rooms_flag"] = (
    data["rooms"].isna()
)

data["repeated_id_flag"] = (
    data["transaction_id"].notna()
    & data["transaction_id"].duplicated(keep=False)
)

data["unmapped_city_flag"] = (
    data["city"].isna()
)

# ==================================================
# 14. SELECT MASTER DATASET COLUMNS
# ==================================================

final_columns = [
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
    "source_file"
]

data = data[final_columns]

data = data.sort_values(
    ["sale_date", "city"]
).reset_index(drop=True)

# ==================================================
# 15. EXPORT MASTER DATASET
# ==================================================

output_file = (
    PROCESSED / "israel_housing_master.csv"
)

data.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# ==================================================
# 16. CREATE CLEANING SUMMARY
# ==================================================

summary = pd.DataFrame({
    "stage": [
        "Original records",
        "After exact duplicate removal",
        "After date filtering",
        "After residential filtering",
        "After valid price filtering"
    ],
    "records": [
        original_count,
        after_duplicates,
        after_date_filter,
        after_residential_filter,
        after_price_filter
    ]
})

summary["records_removed"] = (
    -summary["records"].diff()
).fillna(0).astype(int)

summary.to_csv(
    REPORTS / "cleaning_summary.csv",
    index=False
)

# ==================================================
# 17. DISPLAY FINAL RESULTS
# ==================================================

print("\nCLEANING SUMMARY")
print(summary.to_string(index=False))

print("\nFINAL DATASET SHAPE")
print(data.shape)

print("\nTRANSACTIONS BY CITY")
print(data["city"].value_counts())

print("\nTRANSACTIONS BY YEAR")
print(
    data["sale_year"]
    .value_counts()
    .sort_index()
)

print("\nPROPERTY CATEGORIES")
print(data["property_category"].value_counts())

print("\nPROPERTY TYPES")
print(data["property_type"].value_counts())

print("\nDATA QUALITY FLAGS")

flag_columns = [
    "price_outlier_flag",
    "area_outlier_flag",
    "rooms_outlier_flag",
    "missing_area_flag",
    "missing_rooms_flag",
    "repeated_id_flag",
    "unmapped_city_flag"
]

print(data[flag_columns].sum())

print("\nMEDIAN SALE PRICE")
print(f"NIS {data['sale_price'].median():,.0f}")

print("\nMASTER DATASET SAVED TO:")
print(output_file)

print("\nData cleaning completed successfully.")
