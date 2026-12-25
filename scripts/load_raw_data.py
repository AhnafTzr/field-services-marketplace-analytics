
import duckdb
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
DB_DIR = PROJECT_ROOT / "data" / "warehouse"

DB_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "pex_marketplace.duckdb"

con = duckdb.connect(str(DB_PATH))

datasets = {
    "raw_buyers": "buyers.csv",
    "raw_technicians": "technicians.csv",
    "raw_work_orders": "work_orders.csv",
    "raw_bids": "bids.csv",
    "raw_work_order_events": "work_order_events.csv",
}

for table_name, filename in datasets.items():
    csv_path = RAW_DIR / filename

    con.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT *
        FROM read_csv_auto('{csv_path.as_posix()}', header = true)
    """)

    count = con.execute(
        f"SELECT COUNT(*) FROM {table_name}"
    ).fetchone()[0]

    print(f"Loaded {table_name}: {count} rows")

print("\nDatabase created successfully.")
print(f"Database location: {DB_PATH}")

con.close()
