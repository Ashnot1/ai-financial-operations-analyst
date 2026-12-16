
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "raw"
DB_PATH = ROOT / "database" / "meridian.db"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Define datasets and their unique identifiers
datasets = {
    "departments": ["department"],
    "revenue": ["month", "region", "product_category"],
    "expenses": ["month", "region", "department"],
    "budgets": ["month", "region", "department"],
    "operations": ["month", "region"]
}

# Extract and validate all source data
frames = {}

for table, keys in datasets.items():

    df = pd.read_csv(DATA_DIR / f"{table}.csv")

    if df.isnull().any().any():
        raise ValueError(f"Missing values in {table}")

    if df.duplicated(subset=keys).any():
        raise ValueError(f"Duplicate keys in {table}")

    if "month" in df.columns:
        df["month"] = pd.to_datetime(
            df["month"]
        ).dt.strftime("%Y-%m-%d")

    frames[table] = df

# Validate department relationships
valid_departments = set(
    frames["departments"]["department"]
)

for table in ["expenses", "budgets"]:
    if not set(
        frames[table]["department"]
    ).issubset(valid_departments):
        raise ValueError(f"Invalid department in {table}")

# Check that expense and budget records match
keys = ["month", "region", "department"]

expense_keys = set(
    frames["expenses"][keys].itertuples(
        index=False, name=None
    )
)

budget_keys = set(
    frames["budgets"][keys].itertuples(
        index=False, name=None
    )
)

if expense_keys != budget_keys:
    raise ValueError("Expense and budget records do not match")

print("All datasets passed validation.\n")

# Load validated data into SQLite
conn = sqlite3.connect(DB_PATH)

try:

    for table, df in frames.items():

        df.to_sql(
            table,
            conn,
            if_exists="replace",
            index=False
        )

        columns = ", ".join(datasets[table])

        conn.execute(
            f"CREATE UNIQUE INDEX idx_{table} "
            f"ON {table} ({columns})"
        )

        print(f"{table}: {len(df):,} rows loaded")

    conn.commit()

finally:

    conn.close()

print(f"\nDatabase created successfully:")
print(DB_PATH)
