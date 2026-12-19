"""
Permanent Integrated Market Checkpoint Recovery
================================================

Project:
    Israeli Real Estate Market Analysis

Checkpoint:
    Step 139.5.4

Purpose:
    Recover independently validated integrated market
    datasets, profiling reports, validation reports,
    economic lookup tables and recovery metadata.

The recovery procedure does not require previous
notebook variables or reconstruction of the original
integration pipeline.
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INTEGRATED_DIR = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "integrated_market"
)

METADATA_DIR = INTEGRATED_DIR / "metadata"
LOOKUP_DIR = INTEGRATED_DIR / "economic_lookups"

EXPECTED_DATA_FILES = 53
EXPECTED_CSV_FILES = 51
EXPECTED_AUDIT_CHECKS = 498
EXPECTED_HISTORICAL_CHECKS = 1205

EXPECTED_MASTER_DATASETS = {
    "residential_integrated_2015_2023": {
        "variable": "df_residential_integrated",
        "shape": (299939, 57),
        "missing_values": 32025
    },
    "apartments_integrated_2015_2023": {
        "variable": "df_apartments_integrated",
        "shape": (287146, 62),
        "missing_values": 55035
    }
}

EXPECTED_LOOKUPS = {
    "monthly_core_lookup.parquet": {
        "variable": "df_monthly_core_lookup",
        "shape": (108, 25),
        "key": "integration_period"
    },
    "monthly_extended_lookup.parquet": {
        "variable": "df_monthly_extended_lookup",
        "shape": (108, 17),
        "key": "integration_period"
    },
    "annual_core_lookup.parquet": {
        "variable": "df_annual_core_lookup",
        "shape": (9, 25),
        "key": "integration_year"
    },
    "annual_extended_lookup.parquet": {
        "variable": "df_annual_extended_lookup",
        "shape": (9, 11),
        "key": "integration_year"
    }
}

EXPECTED_METADATA_FILES = [
    "integrated_export_manifest.csv",
    "integrated_export_integrity.csv",
    "integrated_export_collection_summary.csv",
    "integrated_export_validation_results.csv",
    "integrated_csv_serialization_schema.json",
    "integrated_recovery_metadata.json",
    "integrated_export_documentation.md"
]


# ============================================================
# 2. VALIDATION AND FILE INTEGRITY HELPERS
# ============================================================

def require(condition, message):
    """Raise an explicit error when validation fails."""

    if not bool(condition):
        raise ValueError(message)


def calculate_checksum(file_path):
    """Calculate the SHA-256 fingerprint of a file."""

    digest = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(
            lambda: file.read(1024 * 1024),
            b""
        ):
            digest.update(block)

    return digest.hexdigest()


def load_json(file_path):
    """Load a UTF-8 JSON document."""

    with open(file_path, encoding="utf-8") as file:
        return json.load(file)


def verify_file(file_path, expected_checksum):
    """Verify existence, size and SHA-256 checksum."""

    require(
        file_path.is_file(),
        f"Missing file: {file_path}"
    )

    require(
        file_path.stat().st_size > 0,
        f"Empty file: {file_path}"
    )

    require(
        calculate_checksum(file_path)
        == expected_checksum,
        f"Checksum mismatch: {file_path.name}"
    )

    return True


def resolve_registered_path(relative_path):
    """Resolve a manifest path within the integrated directory."""

    file_path = (
        PROJECT_ROOT / relative_path
    ).resolve()

    require(
        file_path.is_relative_to(
            INTEGRATED_DIR.resolve()
        ),
        f"Invalid registered path: {relative_path}"
    )

    return file_path


# ============================================================
# 3. SCHEMA-AWARE CSV RECOVERY
# ============================================================

def restore_csv(file_path, schema, missing_token):
    """Restore the documented CSV representation."""

    dataset = pd.read_csv(
        file_path,
        encoding="utf-8-sig",
        dtype="string",
        keep_default_na=False,
        na_values=[missing_token]
    )

    require(
        list(dataset.columns) == list(schema),
        f"CSV column mismatch: {file_path.name}"
    )

    for column, specification in schema.items():

        serialization_type = specification[
            "serialization_type"
        ]

        serialized_dtype = specification[
            "serialized_dtype"
        ]

        if serialization_type in {
            "integer", "float"
        }:

            dataset[column] = pd.to_numeric(
                dataset[column],
                errors="raise"
            ).astype(serialized_dtype)

        elif serialization_type == "boolean":

            require(
                dataset[column].dropna().isin(
                    ["True", "False"]
                ).all(),
                f"Invalid Boolean values: {column}"
            )

            dataset[column] = (
                dataset[column]
                .map({
                    "True": True,
                    "False": False
                })
                .astype("boolean")
            )

        else:

            dataset[column] = (
                dataset[column].astype("string")
            )

        require(
            str(dataset[column].dtype)
            == serialized_dtype,
            f"CSV dtype mismatch: {column}"
        )

    return dataset


# ============================================================
# 4. MASTER DATASET VALIDATION
# ============================================================

def validate_master_dataset(dataset, name):
    """Validate a recovered integrated master population."""

    specification = EXPECTED_MASTER_DATASETS[name]

    require(
        dataset.shape == specification["shape"],
        f"Unexpected master dimensions: {name}"
    )

    require(
        dataset.columns.is_unique,
        f"Duplicate columns: {name}"
    )

    require(
        dataset["id"].is_unique,
        f"Duplicate transaction identifiers: {name}"
    )

    require(
        dataset["id"].notna().all(),
        f"Missing transaction identifiers: {name}"
    )

    require(
        int(dataset.isna().sum().sum())
        == specification["missing_values"],
        f"Unexpected missing value count: {name}"
    )

    require(
        dataset["city"].nunique() == 20,
        f"Unexpected city coverage: {name}"
    )

    require(
        set(dataset["integration_year"])
        == set(range(2015, 2024)),
        f"Unexpected annual coverage: {name}"
    )

    expected_periods = set(
        pd.period_range(
            "2015-01",
            "2023-12",
            freq="M"
        )
    )

    require(
        set(dataset["integration_period"])
        == expected_periods,
        f"Unexpected monthly coverage: {name}"
    )

    dates = pd.to_datetime(
        dataset["sale_date"],
        errors="raise"
    )

    require(
        dates.notna().all(),
        f"Missing sale dates: {name}"
    )

    require(
        dataset["integration_period"].eq(
            dates.dt.to_period("M")
        ).all(),
        f"Integration period mismatch: {name}"
    )

    require(
        dataset["integration_year"].eq(
            dates.dt.year
        ).all(),
        f"Integration year mismatch: {name}"
    )

    require(
        dataset["integration_month"].eq(
            dates.dt.month
        ).all(),
        f"Integration month mismatch: {name}"
    )

    require(
        dataset["sale_price"].notna().all()
        and dataset["sale_price"].gt(0).all(),
        f"Invalid sale prices: {name}"
    )

    macro_columns = [
        column
        for column in dataset.columns
        if column.startswith("macro_m_")
    ]

    require(
        len(macro_columns) == 24,
        f"Unexpected economic variable count: {name}"
    )

    require(
        dataset[macro_columns].notna().all().all(),
        f"Missing economic values: {name}"
    )

    require(
        np.isfinite(
            dataset[macro_columns].to_numpy(
                dtype=float
            )
        ).all(),
        f"Nonfinite economic values: {name}"
    )

    require(
        len(
            dataset[
                ["city", "integration_period"]
            ].drop_duplicates()
        ) == 2160,
        f"Incomplete city-month coverage: {name}"
    )

    return True


# ============================================================
# 5. MAIN RECOVERY FUNCTION
# ============================================================

def restore_integrated_checkpoints(
    include_reports=True,
    verbose=True
):
    """
    Restore the integrated market analytical environment.

    Parameters
    ----------
    include_reports : bool
        True restores all 53 registered datasets.
        False restores only the two master datasets,
        while still verifying all registered file hashes.

    verbose : bool
        Display recovery progress and summary.

    Returns
    -------
    dict
        Recovered DataFrames, lookup tables, metadata,
        project paths and recovery status.
    """

    start_time = time.perf_counter()

    if verbose:
        print("=" * 70)
        print("PERMANENT INTEGRATED CHECKPOINT RECOVERY")
        print("=" * 70)

    # --------------------------------------------------------
    # A. Recover original metadata
    # --------------------------------------------------------

    for filename in EXPECTED_METADATA_FILES:

        file_path = METADATA_DIR / filename

        require(
            file_path.is_file()
            and file_path.stat().st_size > 0,
            f"Missing or empty metadata: {filename}"
        )

    manifest = pd.read_csv(
        METADATA_DIR
        / "integrated_export_manifest.csv",
        encoding="utf-8-sig",
        keep_default_na=False
    )

    recovery_metadata = load_json(
        METADATA_DIR
        / "integrated_recovery_metadata.json"
    )

    csv_schemas = load_json(
        METADATA_DIR
        / "integrated_csv_serialization_schema.json"
    )

    audit_metadata = load_json(
        METADATA_DIR
        / "independent_integrated_audit_metadata.json"
    )

    require(
        len(manifest) == EXPECTED_DATA_FILES,
        "Unexpected manifest size."
    )

    require(
        manifest["dataset"].is_unique,
        "Duplicate manifest dataset names."
    )

    require(
        manifest["relative_path"].is_unique,
        "Duplicate manifest paths."
    )

    require(
        manifest["collection"].value_counts().to_dict()
        == {
            "Master": 2,
            "Profiling": 18,
            "Validation": 33
        },
        "Unexpected manifest collections."
    )

    require(
        len(csv_schemas) == EXPECTED_CSV_FILES,
        "Unexpected CSV schema count."
    )

    require(
        set(csv_schemas) == set(
            manifest.loc[
                manifest["file_format"].eq("csv"),
                "dataset"
            ]
        ),
        "CSV schema coverage mismatch."
    )

    require(
        recovery_metadata["checkpoint"] == "139.5.2",
        "Unexpected export checkpoint."
    )

    require(
        audit_metadata["checkpoint"] == "139.5.3",
        "Unexpected independent audit checkpoint."
    )

    require(
        audit_metadata["audit_successful"] is True,
        "Independent disk audit not approved."
    )

    require(
        audit_metadata["validation"][
            "current_checks_passed"
        ] == EXPECTED_AUDIT_CHECKS,
        "Unexpected independent audit check count."
    )

    require(
        audit_metadata["validation"][
            "current_checks_failed"
        ] == 0,
        "Independent audit contains failed checks."
    )

    require(
        audit_metadata["validation"][
            "cumulative_reported_checks"
        ] == EXPECTED_HISTORICAL_CHECKS,
        "Unexpected cumulative validation count."
    )

    missing_token = recovery_metadata[
        "storage"
    ]["csv_missing_value_token"]

    # --------------------------------------------------------
    # B. Verify independent audit documentation
    # --------------------------------------------------------

    audit_reports = audit_metadata["exported_reports"]

    require(
        len(audit_reports) == 6,
        "Unexpected independent audit report count."
    )

    restored_audit_reports = {}

    for record in audit_reports:

        filename = record["file"]

        require(
            Path(filename).name == filename,
            "Invalid audit report filename."
        )

        file_path = METADATA_DIR / filename

        verify_file(
            file_path,
            record["sha256"]
        )

        dataset = pd.read_csv(
            file_path,
            encoding="utf-8-sig",
            keep_default_na=False
        )

        require(
            dataset.shape == (
                record["rows"],
                record["columns"]
            ),
            f"Audit report dimensions changed: {filename}"
        )

        restored_audit_reports[
            file_path.stem
        ] = dataset

    audit_results = restored_audit_reports[
        "independent_integrated_audit_results"
    ]

    require(
        len(audit_results) == EXPECTED_AUDIT_CHECKS,
        "Unexpected saved audit result count."
    )

    require(
        audit_results["status"].eq("PASSED").all(),
        "Saved independent audit contains failures."
    )

    if verbose:
        print("\nIndependent audit documentation verified.")

    # --------------------------------------------------------
    # C. Verify and recover registered datasets
    # --------------------------------------------------------

    restored_datasets = {}

    file_verification_records = []

    for _, record in manifest.iterrows():

        name = record["dataset"]

        file_path = resolve_registered_path(
            record["relative_path"]
        )

        verify_file(
            file_path,
            record["sha256"]
        )

        require(
            file_path.stat().st_size
            == int(record["file_size_bytes"]),
            f"File size mismatch: {name}"
        )

        should_load = (
            include_reports
            or record["collection"] == "Master"
        )

        if should_load:

            if record["file_format"] == "parquet":

                dataset = pd.read_parquet(
                    file_path,
                    engine="pyarrow"
                )

            elif record["file_format"] == "csv":

                dataset = restore_csv(
                    file_path,
                    csv_schemas[name],
                    missing_token
                )

            else:

                raise ValueError(
                    f"Unsupported format: {name}"
                )

            require(
                dataset.shape == (
                    int(record["rows"]),
                    int(record["columns"])
                ),
                f"Recovered dimensions mismatch: {name}"
            )

            require(
                int(dataset.isna().sum().sum())
                == int(record["missing_values"]),
                f"Recovered missing values mismatch: {name}"
            )

            require(
                dataset.columns.is_unique,
                f"Duplicate recovered columns: {name}"
            )

            restored_datasets[name] = dataset

        file_verification_records.append({
            "dataset": name,
            "collection": record["collection"],
            "checksum_verified": True,
            "loaded": should_load,
            "status": "PASSED"
        })

    file_verification = pd.DataFrame(
        file_verification_records
    )

    # --------------------------------------------------------
    # D. Recover master population aliases
    # --------------------------------------------------------

    restored = {}

    for name, specification in (
        EXPECTED_MASTER_DATASETS.items()
    ):

        dataset = restored_datasets[name]

        validate_master_dataset(
            dataset,
            name
        )

        restored[
            specification["variable"]
        ] = dataset

        if verbose:
            print(
                f"{name}: "
                f"{dataset.shape} | VERIFIED"
            )

    residential = restored[
        "df_residential_integrated"
    ]

    apartments = restored[
        "df_apartments_integrated"
    ]

    require(
        apartments["id"].isin(
            residential["id"]
        ).all(),
        "Apartment population is not a residential subset."
    )

    require(
        len(residential) - len(apartments) == 12793,
        "Unexpected population difference."
    )

    # --------------------------------------------------------
    # E. Recover protected economic lookups
    # --------------------------------------------------------

    expected_lookup_checksums = recovery_metadata[
        "protected_economic_lookup_checksums"
    ]

    require(
        set(expected_lookup_checksums)
        == set(EXPECTED_LOOKUPS),
        "Unexpected protected economic lookup inventory."
    )

    restored_lookups = {}

    for filename, specification in (
        EXPECTED_LOOKUPS.items()
    ):

        file_path = LOOKUP_DIR / filename

        verify_file(
            file_path,
            expected_lookup_checksums[filename]
        )

        lookup = pd.read_parquet(
            file_path,
            engine="pyarrow"
        )

        require(
            lookup.shape == specification["shape"],
            f"Unexpected lookup dimensions: {filename}"
        )

        require(
            lookup[specification["key"]].is_unique,
            f"Duplicate lookup keys: {filename}"
        )

        require(
            lookup.notna().all().all(),
            f"Missing lookup values: {filename}"
        )

        restored[
            specification["variable"]
        ] = lookup

        restored_lookups[
            Path(filename).stem
        ] = lookup

    # --------------------------------------------------------
    # F. Revalidate integrated economic values
    # --------------------------------------------------------

    monthly_lookup = restored[
        "df_monthly_core_lookup"
    ].set_index("integration_period")

    macro_columns = list(monthly_lookup.columns)

    require(
        len(macro_columns) == 24,
        "Unexpected monthly core indicator count."
    )

    economic_values_verified = 0

    for dataset in [
        residential,
        apartments
    ]:

        for column in macro_columns:

            expected_values = dataset[
                "integration_period"
            ].map(
                monthly_lookup[column]
            )

            require(
                dataset[column].equals(
                    expected_values
                ),
                f"Integrated economic mismatch: {column}"
            )

            economic_values_verified += len(dataset)

    # --------------------------------------------------------
    # G. Revalidate shared population values
    # --------------------------------------------------------

    shared_columns = [
        column
        for column in residential.columns
        if column in apartments.columns
    ]

    require(
        len(shared_columns) == 57,
        "Unexpected shared column count."
    )

    residential_indexed = residential.set_index(
        "id",
        drop=False
    )

    apartment_ids = apartments["id"]

    cross_values_verified = 0

    for column in shared_columns:

        residential_values = (
            residential_indexed
            .loc[apartment_ids, column]
            .reset_index(drop=True)
        )

        apartment_values = (
            apartments[column]
            .reset_index(drop=True)
        )

        require(
            residential_values.equals(
                apartment_values
            ),
            f"Cross-population mismatch: {column}"
        )

        cross_values_verified += len(apartments)

    del residential_indexed

    # --------------------------------------------------------
    # H. Restore analytical report variables
    # --------------------------------------------------------

    if include_reports:

        for _, record in manifest.iterrows():

            if record["collection"] == "Master":
                continue

            restored[
                record["source_dataframe"]
            ] = restored_datasets[
                record["dataset"]
            ]

        restored["integrated_profiling_registry"] = {
            name: restored_datasets[name]
            for name in manifest.loc[
                manifest["collection"].eq("Profiling"),
                "dataset"
            ]
        }

        restored["integrated_validation_report_sources"] = {
            name: restored_datasets[name]
            for name in manifest.loc[
                manifest["collection"].eq("Validation"),
                "dataset"
            ]
        }

        require(
            len(restored[
                "integrated_profiling_registry"
            ]) == 18,
            "Unexpected restored profiling count."
        )

        require(
            len(restored[
                "step139_validation_report"
            ]) == 142,
            "Unexpected integration history count."
        )

        require(
            restored[
                "step139_validation_report"
            ]["status"].eq("PASSED").all(),
            "Historical integration checks contain failures."
        )

    # --------------------------------------------------------
    # I. Restore notebook paths and configuration
    # --------------------------------------------------------

    restored.update({

        "project_root": PROJECT_ROOT,

        "data_dir": PROJECT_ROOT / "data",

        "raw_dir":
            PROJECT_ROOT / "data" / "raw",

        "processed_dir":
            PROJECT_ROOT / "data" / "processed",

        "external_dir":
            PROJECT_ROOT / "data" / "external",

        "checkpoint_dir":
            PROJECT_ROOT / "data" / "processed"
            / "checkpoints",

        "economic_dir":
            PROJECT_ROOT / "data" / "processed"
            / "economic_indicators",

        "economic_master_dir":
            PROJECT_ROOT / "data" / "processed"
            / "economic_indicators" / "master",

        "economic_specialized_dir":
            PROJECT_ROOT / "data" / "processed"
            / "economic_indicators" / "specialized",

        "economic_tableau_dir":
            PROJECT_ROOT / "data" / "processed"
            / "economic_indicators" / "tableau",

        "economic_metadata_dir":
            PROJECT_ROOT / "data" / "processed"
            / "economic_indicators" / "metadata",

        "integrated_dir": INTEGRATED_DIR,

        "integrated_master_dir":
            INTEGRATED_DIR / "master",

        "integrated_profiling_dir":
            INTEGRATED_DIR / "profiling",

        "integrated_validation_dir":
            INTEGRATED_DIR / "validation",

        "integrated_aggregated_dir":
            INTEGRATED_DIR / "aggregated",

        "integrated_specialized_dir":
            INTEGRATED_DIR / "specialized",

        "integrated_tableau_dir":
            INTEGRATED_DIR / "tableau",

        "integrated_metadata_dir":
            METADATA_DIR,

        "economic_lookup_dir":
            LOOKUP_DIR,

        "dashboard_dir":
            PROJECT_ROOT / "dashboards"
            / "integrated_market",

        "ANALYSIS_START_YEAR": 2015,

        "ANALYSIS_END_YEAR": 2023,

        "BASE_YEAR": 2015,

        "EXPECTED_CITIES": 20,

        "EXPECTED_TRANSACTION_RECORDS": 299939,

        "EXPECTED_ECONOMIC_MONTHS": 108,

        "RANDOM_STATE": 42,

        "MONTHLY_LOOKUP_KEY": "integration_period",

        "ANNUAL_LOOKUP_KEY": "integration_year"
    })

    # --------------------------------------------------------
    # J. Restore metadata and approved checkpoint status
    # --------------------------------------------------------

    restored.update(restored_audit_reports)

    restored.update({

        "integrated_export_manifest":
            manifest,

        "integrated_recovery_metadata":
            recovery_metadata,

        "integrated_csv_schema_registry":
            csv_schemas,

        "independent_integrated_audit_metadata":
            audit_metadata,

        "integrated_checkpoint_file_verification":
            file_verification,

        "final_recovered_lookups": {
            "monthly_core":
                restored["df_monthly_core_lookup"],

            "monthly_extended":
                restored["df_monthly_extended_lookup"],

            "annual_core":
                restored["df_annual_core_lookup"],

            "annual_extended":
                restored["df_annual_extended_lookup"]
        },

        "residential_integration_successful": True,

        "apartment_integration_successful": True,

        "cross_population_consistent": True,

        "integrated_persistent_export_successful": True,

        "independent_integrated_audit_successful": True,

        "integrated_checkpoint_recovery_successful": True,

        "integrated_profiling_successful":
            include_reports,

        "integrated_historical_validation_checks":
            EXPECTED_HISTORICAL_CHECKS
    })

    # --------------------------------------------------------
    # K. Generate recovery summary
    # --------------------------------------------------------

    elapsed_seconds = (
        time.perf_counter() - start_time
    )

    recovery_summary = {

        "registered_files_verified":
            len(file_verification),

        "registered_datasets_loaded":
            len(restored_datasets),

        "master_datasets_loaded": 2,

        "csv_reports_loaded":
            len(restored_datasets) - 2,

        "economic_lookups_loaded":
            len(restored_lookups),

        "audit_reports_loaded":
            len(restored_audit_reports),

        "residential_transactions":
            len(residential),

        "apartment_transactions":
            len(apartments),

        "combined_population_rows":
            len(residential) + len(apartments),

        "economic_values_verified":
            economic_values_verified,

        "cross_population_values_verified":
            cross_values_verified,

        "historical_validation_checks":
            EXPECTED_HISTORICAL_CHECKS,

        "recovery_seconds":
            elapsed_seconds,

        "recovery_successful": True
    }

    restored[
        "integrated_checkpoint_recovery_summary"
    ] = recovery_summary

    if verbose:

        print("\n" + "=" * 70)
        print("PERMANENT CHECKPOINT RECOVERY SUMMARY")
        print("=" * 70)

        for name, value in recovery_summary.items():

            label = name.replace("_", " ").capitalize()

            if isinstance(value, bool):

                print(f"{label}: {value}")

            elif isinstance(value, int):

                print(f"{label}: {value:,}")

            elif isinstance(value, float):

                print(f"{label}: {value:.2f}")

            else:

                print(f"{label}: {value}")

        print("\nCheckpoint recovery: SUCCESSFUL")
        print("No persistent files modified.")
        print("Integrated analytical environment restored.")

    return restored


# ============================================================
# 6. STANDALONE SCRIPT EXECUTION
# ============================================================

if __name__ == "__main__":

    recovered_checkpoints = (
        restore_integrated_checkpoints(
            include_reports=True,
            verbose=True
        )
    )
