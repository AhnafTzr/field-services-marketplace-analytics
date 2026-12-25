
import duckdb
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "warehouse" / "pex_marketplace.duckdb"

con = duckdb.connect(str(DB_PATH), read_only=True)

checks = {
    "Duplicate work orders": """
        SELECT COUNT(*) - COUNT(DISTINCT work_order_id)
        FROM raw_work_orders
    """,
    "Duplicate events": """
        SELECT COUNT(*) - COUNT(DISTINCT event_id)
        FROM raw_work_order_events
    """,
    "Missing buyer regions": """
        SELECT COUNT(*)
        FROM raw_buyers
        WHERE region IS NULL OR region = ''
    """,
    "Missing bid amounts": """
        SELECT COUNT(*)
        FROM raw_bids
        WHERE bid_amount IS NULL
    """,
    "Invalid work order categories": """
        SELECT COUNT(*)
        FROM raw_work_orders
        WHERE category NOT IN ('Networking', 'POS', 'Cabling')
    """
}

print("RAW DATA QUALITY VERIFICATION")
print("-" * 40)

for description, query in checks.items():
    result = con.execute(query).fetchone()[0]
    print(f"{description}: {result}")

con.close()
