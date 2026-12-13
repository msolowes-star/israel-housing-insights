
import pandas as pd
from pathlib import Path

# Define project folders
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = PROJECT_ROOT / "data" / "raw"
REPORTS = PROJECT_ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

# Find all Excel files
files = sorted(RAW_DATA.rglob("*.xlsx"))

audit_results = []
property_types = {}
reference_columns = None

print(f"Auditing {len(files)} Excel files...\n", flush=True)

for file in files:

    print(f"Processing: {file.name}", flush=True)

    df = pd.read_excel(file)

    # Check column consistency
    if reference_columns is None:
        reference_columns = set(df.columns)

    same_columns = set(df.columns) == reference_columns

    # Convert transaction dates
    dates = pd.to_datetime(
        df["DEALDATETIME"],
        errors="coerce"
    )

    # Convert prices to numeric
    prices = pd.to_numeric(
        df["DEALAMOUNT"]
        .astype(str)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    # Count property types
    for property_type, count in (
        df["DEALNATUREDESCRIPTION"]
        .value_counts()
        .items()
    ):
        property_types[property_type] = (
            property_types.get(property_type, 0)
            + count
        )

    # Extract city name
    city = file.stem.split("-", 1)[-1]

    # Collect audit information
    audit_results.append({
        "city": city,
        "transactions": len(df),
        "columns": len(df.columns),
        "consistent_columns": same_columns,
        "earliest_sale": dates.min(),
        "latest_sale": dates.max(),
        "missing_dates": dates.isna().sum(),
        "missing_prices": prices.isna().sum(),
        "missing_rooms": df["ASSETROOMNUM"].isna().sum(),
        "missing_area_candidate": df["DEALNATURE"].isna().sum(),
        "missing_property_type": df["DEALNATUREDESCRIPTION"].isna().sum(),
        "duplicate_rows": df.duplicated().sum()
    })

# Create audit summary
audit_df = pd.DataFrame(audit_results)

print("\nDATASET AUDIT SUMMARY")
print("=" * 70)
print(audit_df.to_string(index=False))

print("\nTOTAL TRANSACTIONS:")
print(f"{audit_df['transactions'].sum():,}")

print("\nOVERALL DATE RANGE:")
print(audit_df["earliest_sale"].min())
print(audit_df["latest_sale"].max())

print("\nPROPERTY TYPES:")
types_df = pd.Series(property_types).sort_values(
    ascending=False
)
print(types_df.to_string())

# Export audit reports
audit_df.to_csv(
    REPORTS / "data_audit.csv",
    index=False,
    encoding="utf-8-sig"
)

types_df.rename("transactions").to_csv(
    REPORTS / "property_types.csv",
    encoding="utf-8-sig"
)

print("\nAudit reports saved successfully.")
