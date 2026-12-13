
import pandas as pd
from pathlib import Path

# Locate the raw data folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = PROJECT_ROOT / "data" / "raw"

# Find all Excel files
files = sorted(RAW_DATA.rglob("*.xlsx"))

print(f"Total Excel files found: {len(files)}")

# List all available files
print("\nAvailable city files:")
for file in files:
    print(file.name)

# Inspect the first Excel file
if files:
    sample_file = files[0]

    print(f"\nInspecting: {sample_file.name}")

    excel = pd.ExcelFile(sample_file)
    print("\nSheet names:")
    print(excel.sheet_names)

    df = pd.read_excel(sample_file, nrows=10)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head().to_string())

    print("\nData types (sample):")
    print(df.dtypes)
else:
    print("No Excel files found.")
