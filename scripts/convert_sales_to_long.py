
from pathlib import Path
import pandas as pd
import numpy as np
import psutil
import gc
import json
import shutil
import os

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "data" / "raw"
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed"

SALES_FILE = DATA_PATH / "sales_train_validation.csv"
CALENDAR_FILE = DATA_PATH / "calendar.csv"

OUTPUT_FILE = PROCESSED_PATH / "sales_daily_long.csv.gz"

CHUNK_DIR = PROCESSED_PATH / "sales_long_chunks"
CHECKPOINT_FILE = CHUNK_DIR / "checkpoint.json"

CHUNK_SIZE = 100

# --------------------------------------------------
# 2. VALIDATE INPUTS
# --------------------------------------------------

if not SALES_FILE.exists():
    raise FileNotFoundError(SALES_FILE)

if not CALENDAR_FILE.exists():
    raise FileNotFoundError(CALENDAR_FILE)

if OUTPUT_FILE.exists():
    raise FileExistsError(
        "Final output already exists. Refusing to overwrite."
    )

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)
CHUNK_DIR.mkdir(parents=True, exist_ok=True)

print("SUPPLYCHAINIQ DATA CONVERSION")
print("-" * 50)

# --------------------------------------------------
# 3. LOAD CALENDAR MAPPING
# --------------------------------------------------

calendar = pd.read_csv(
    CALENDAR_FILE,
    usecols=["d", "date", "wm_yr_wk"]
)

date_mapping = calendar.set_index("d")["date"].to_dict()
week_mapping = calendar.set_index("d")["wm_yr_wk"].to_dict()

print("Calendar loaded:", len(calendar), "records")

# --------------------------------------------------
# 4. RESUME INFORMATION
# --------------------------------------------------

checkpoint = {"next_chunk_index": 0}

if CHECKPOINT_FILE.exists():
    with open(CHECKPOINT_FILE, "r") as f:
        checkpoint = json.load(f)

print(
    "Previous checkpoint:",
    checkpoint["next_chunk_index"]
)

# --------------------------------------------------
# 5. PROCESS SALES IN CHUNKS
# --------------------------------------------------

metadata_columns = [
    "id",
    "item_id",
    "dept_id",
    "cat_id",
    "store_id",
    "state_id"
]

total_chunks = 0
total_rows = 0
skipped_chunks = 0

reader = pd.read_csv(
    SALES_FILE,
    chunksize=CHUNK_SIZE,
    low_memory=True
)

for chunk_index, sales_chunk in enumerate(reader):

    chunk_file = CHUNK_DIR / (
        f"chunk_{chunk_index:05d}.csv.gz"
    )

    if not all(
        column in sales_chunk.columns
        for column in metadata_columns
    ):
        raise ValueError("Required metadata columns missing.")

    sales_columns = [
        col for col in sales_chunk.columns
        if col.startswith("d_")
    ]

    expected_chunk_rows = (
        len(sales_chunk) * len(sales_columns)
    )

    # Skip previously completed chunks
    if chunk_file.exists():

        skipped_chunks += 1
        total_rows += expected_chunk_rows
        total_chunks += 1

        print(
            f"Chunk {chunk_index + 1}: Already completed. Skipping."
        )

    else:

        # Convert wide format to long format
        sales_long = sales_chunk.melt(
            id_vars=metadata_columns,
            value_vars=sales_columns,
            var_name="d",
            value_name="sales"
        )

        # Map calendar information
        sales_long["date"] = sales_long["d"].map(date_mapping)
        sales_long["wm_yr_wk"] = sales_long["d"].map(week_mapping)

        # Validate mappings
        if sales_long["date"].isna().any():
            raise ValueError(
                f"Missing date mapping in chunk {chunk_index}"
            )

        if sales_long["wm_yr_wk"].isna().any():
            raise ValueError(
                f"Missing week mapping in chunk {chunk_index}"
            )

        # Arrange final column order
        final_columns = metadata_columns + [
            "d",
            "sales",
            "date",
            "wm_yr_wk"
        ]

        sales_long = sales_long[final_columns]

        # Write temporary file first
        temp_file = chunk_file.with_name(
            chunk_file.name + ".tmp"
        )

        sales_long.to_csv(
            temp_file,
            index=False,
            header=(chunk_index == 0),
            compression="gzip"
        )

        # Atomic rename after successful writing
        os.replace(temp_file, chunk_file)

        total_rows += len(sales_long)
        total_chunks += 1

        print(
            f"Chunk {chunk_index + 1} completed | "
            f"Rows: {len(sales_long):,} | "
            f"Total rows: {total_rows:,}"
        )

        # Release memory
        del sales_long

    # Update checkpoint after every completed chunk
    checkpoint["next_chunk_index"] = chunk_index + 1

    temp_checkpoint = CHECKPOINT_FILE.with_name(
        "checkpoint.tmp"
    )

    with open(temp_checkpoint, "w") as f:
        json.dump(checkpoint, f)

    os.replace(temp_checkpoint, CHECKPOINT_FILE)

    del sales_chunk
    gc.collect()

    # Monitor memory
    memory = psutil.virtual_memory()

    print(
        f"Available RAM: "
        f"{memory.available / (1024**3):.2f} GB"
    )

    if memory.available < 0.75 * (1024**3):
        print("WARNING: Low available memory.")
        print("Stopping safely. Rerun this script to resume.")
        break

else:

    # --------------------------------------------------
    # 6. VERIFY ALL CHUNKS
    # --------------------------------------------------

    expected_rows = 30490 * 1913

    chunk_files = sorted(
        CHUNK_DIR.glob("chunk_*.csv.gz")
    )

    if total_rows != expected_rows:
        raise ValueError(
            f"Row count mismatch: {total_rows:,} "
            f"versus {expected_rows:,}"
        )

    if len(chunk_files) != total_chunks:
        raise ValueError("Chunk file count mismatch.")

    # --------------------------------------------------
    # 7. COMBINE GZIP MEMBERS
    # --------------------------------------------------

    print("\nAll chunks completed.")
    print("Combining compressed files...")

    temp_output = PROCESSED_PATH / (
        "sales_daily_long_building.csv.gz"
    )

    with open(temp_output, "wb") as destination:

        for chunk_file in chunk_files:
            with open(chunk_file, "rb") as source:
                shutil.copyfileobj(source, destination)

    # Final file created only after successful assembly
    os.replace(temp_output, OUTPUT_FILE)

    print("\nFINAL CONVERSION COMPLETED")
    print("-" * 50)
    print("Total chunks:", total_chunks)
    print("Previously completed chunks skipped:", skipped_chunks)
    print("Total records:", f"{total_rows:,}")
    print("Output file:", OUTPUT_FILE)
    print(
        "File size:",
        round(OUTPUT_FILE.stat().st_size / (1024**2), 2),
        "MB"
    )
    print("Raw files unchanged.")

    # Save checkpoint and chunk files for audit/resume.
    gc.collect()

