# Restore saved analytical DataFrame checkpoints

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

CHECKPOINT_DIR = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "checkpoints"
)

EXPECTED_SHAPES = {
    "df": (299939, 29),
    "df_apartments": (287146, 34),
    "df_floor_analysis": (287146, 55),
    "stratified_floor_premiums": (111, 11),
    "floor_sensitivity_results": (259, 11),
    "floor_correlation_summary": (3, 4)
}


def restore_checkpoints():

    restored_dataframes = {}

    print("RESTORING DATAFRAME CHECKPOINTS")
    print("=" * 60)

    for name, expected_shape in EXPECTED_SHAPES.items():

        file_path = CHECKPOINT_DIR / f"{name}.parquet"

        if not file_path.exists():

            raise FileNotFoundError(
                f"Checkpoint not found: {file_path}"
            )

        dataframe = pd.read_parquet(file_path)

        assert dataframe.shape == expected_shape, (
            f"Unexpected dimensions for {name}: "
            f"{dataframe.shape}"
        )

        restored_dataframes[name] = dataframe

        print(
            f"RESTORED: {name} | "
            f"{len(dataframe):,} rows | "
            f"{len(dataframe.columns)} columns"
        )

    print("\nAll checkpoints successfully restored!")

    return restored_dataframes


if __name__ == "__main__":

    restored_checkpoints = restore_checkpoints()