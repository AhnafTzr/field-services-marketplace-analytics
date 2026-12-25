
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path
from uuid import uuid4

# Reproducible synthetic data
random.seed(42)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 12, 31)


def random_date(start=START_DATE, end=END_DATE):
    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))


def write_csv(filename, rows):
    if not rows:
        return

    with (RAW_DIR / filename).open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Created {filename}: {len(rows)} rows")


# 1. Buyers
buyers = []

for i in range(1, 31):
    buyers.append({
        "buyer_id": f"B{i:04d}",
        "buyer_name": f"Buyer Company {i}",
        "industry": random.choice([
            "Retail", "Healthcare", "Banking",
            "Telecommunications", "Hospitality"
        ]),
        "region": random.choice([
            "Dhaka", "Chattogram", "Sylhet",
            "Rajshahi", "Khulna"
        ]),
        "created_at": random_date().isoformat()
    })


# 2. Technicians
technicians = []

for i in range(1, 81):
    technicians.append({
        "technician_id": f"T{i:04d}",
        "technician_name": f"Technician {i}",
        "primary_category": random.choice([
            "Networking", "POS", "Cabling"
        ]),
        "region": random.choice([
            "Dhaka", "Chattogram", "Sylhet",
            "Rajshahi", "Khulna"
        ]),
        "hourly_rate": round(random.uniform(300, 1200), 2),
        "is_active": random.choice([True, True, True, False])
    })


# 3. Work orders
work_orders = []
categories = ["Networking", "POS", "Cabling"]

for i in range(1, 501):
    created = random_date()
    scheduled = created + timedelta(days=random.randint(1, 20))
    status = random.choices(
        ["completed", "cancelled", "open", "assigned"],
        weights=[65, 12, 15, 8]
    )[0]

    assigned = (
        random.choice(technicians)["technician_id"]
        if status in ["completed", "assigned"]
        else ""
    )

    work_orders.append({
        "work_order_id": f"WO{i:05d}",
        "buyer_id": random.choice(buyers)["buyer_id"],
        "assigned_technician_id": assigned,
        "category": random.choice(categories),
        "region": random.choice([
            "Dhaka", "Chattogram", "Sylhet",
            "Rajshahi", "Khulna"
        ]),
        "created_at": created.isoformat(),
        "scheduled_at": scheduled.isoformat(),
        "status": status,
        "estimated_value": round(random.uniform(1500, 25000), 2),
        "actual_value": (
            round(random.uniform(1500, 25000), 2)
            if status == "completed" else ""
        )
    })


# 4. Bids
bids = []

for i in range(1, 1201):
    order = random.choice(work_orders)

    bids.append({
        "bid_id": f"BID{i:06d}",
        "work_order_id": order["work_order_id"],
        "technician_id": random.choice(technicians)["technician_id"],
        "bid_amount": round(random.uniform(1500, 25000), 2),
        "bid_status": random.choice([
            "submitted", "accepted", "rejected", "withdrawn"
        ]),
        "submitted_at": random_date().isoformat()
    })


# 5. Work order events
events = []

event_types = [
    "created", "bid_received", "assigned",
    "technician_checked_in", "completed", "cancelled"
]

for order in work_orders:
    event_time = datetime.fromisoformat(order["created_at"])

    applicable_events = ["created"]

    if order["status"] in ["completed", "assigned"]:
        applicable_events.extend([
            "bid_received", "assigned", "technician_checked_in"
        ])

    if order["status"] == "completed":
        applicable_events.append("completed")
    elif order["status"] == "cancelled":
        applicable_events.append("cancelled")

    for event_type in applicable_events:
        event_time += timedelta(
            hours=random.randint(1, 72)
        )

        events.append({
            "event_id": str(uuid4()),
            "work_order_id": order["work_order_id"],
            "event_type": event_type,
            "event_timestamp": event_time.isoformat(),
            "event_source": "synthetic_generator"
        })


# Introduce intentional data-quality issues

# Duplicate a work order
work_orders.append(work_orders[0].copy())

# Add a missing buyer region
buyers[0]["region"] = ""

# Add a missing bid amount
bids[0]["bid_amount"] = ""

# Add an invalid work order category
work_orders[1]["category"] = "Other"

# Introduce a duplicate event
events.append(events[0].copy())


# Write datasets
write_csv("buyers.csv", buyers)
write_csv("technicians.csv", technicians)
write_csv("work_orders.csv", work_orders)
write_csv("bids.csv", bids)
write_csv("work_order_events.csv", events)

print("\nSynthetic data generation completed.")
print(f"Output directory: {RAW_DIR}")
