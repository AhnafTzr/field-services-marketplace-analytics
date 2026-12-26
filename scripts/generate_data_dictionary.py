import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "dbt_project" / "target" / "catalog.json"
MANIFEST_PATH = ROOT / "dbt_project" / "target" / "manifest.json"
OUTPUT_PATH = ROOT / "docs" / "data_dictionary.md"

TABLE_METADATA = {
    "raw_buyers": ("One row per source buyer record.", "buyer_id"),
    "raw_technicians": ("One row per source technician record.", "technician_id"),
    "raw_work_orders": ("One row per source work-order record; includes the deliberate duplicate.", "work_order_id"),
    "raw_bids": ("One row per source bid record.", "bid_id"),
    "raw_work_order_events": ("One row per source work-order event; includes the deliberate duplicate.", "event_id"),

    "stg_buyers": ("One row per raw buyer record.", "buyer_id"),
    "stg_technicians": ("One row per raw technician record.", "technician_id"),
    "stg_work_orders": ("One row per raw work-order record; duplicates are retained.", "work_order_id"),
    "stg_bids": ("One row per raw bid record.", "bid_id"),
    "stg_work_order_events": ("One row per raw event record.", "event_id"),

    "int_work_orders_enriched": ("One row per source work-order record, including duplicates.", "work_order_id (not unique)"),
    "int_work_order_event_metrics": ("One row per distinct work order with aggregated event timestamps.", "work_order_id"),
    "int_work_order_bid_metrics": ("One row per work order with at least one bid.", "work_order_id"),

    "dim_buyers": ("One row per unique buyer.", "buyer_id"),
    "dim_technicians": ("One row per unique technician.", "technician_id"),
    "dim_work_orders": ("One row per unique work order after deduplication.", "work_order_id"),
    "fct_work_orders": ("One row per unique work order; central operational fact table.", "work_order_id"),

    "mart_marketplace_liquidity": ("One row per work-order date, category, and region.", "work_order_date + category + work_order_region"),
    "mart_service_delivery": ("One row per work-order date, category, and region.", "work_order_date + category + work_order_region"),
}

COLUMN_DESCRIPTIONS = {
    "buyer_id": "Unique identifier for a buyer.",
    "buyer_name": "Name of the buyer company.",
    "buyer_region": "Region associated with the buyer.",
    "buyer_created_at": "Timestamp when the buyer was registered.",
    "industry": "Industry in which the buyer operates.",
    "technician_id": "Unique identifier for a technician.",
    "technician_name": "Name of the technician.",
    "primary_category": "Technician's primary service category.",
    "technician_primary_category": "Primary service category of the assigned technician.",
    "hourly_rate": "Technician's hourly service rate.",
    "technician_hourly_rate": "Hourly rate of the assigned technician.",
    "is_active": "Indicates whether the technician is active.",
    "technician_is_active": "Indicates whether the assigned technician is active.",
    "work_order_id": "Unique identifier assigned to a work order.",
    "assigned_technician_id": "Identifier of the technician assigned to the work order; may be null.",
    "category": "Service category requested for the work order.",
    "region": "Operational region associated with the record.",
    "work_order_region": "Region in which the work order is to be delivered.",
    "created_at": "Timestamp when the work order or source record was created.",
    "scheduled_at": "Scheduled service appointment timestamp.",
    "status": "Current or final work-order status.",
    "estimated_value": "Estimated monetary value of the work order.",
    "actual_value": "Recorded actual monetary value of the work order.",
    "bid_id": "Unique identifier assigned to a bid.",
    "bid_amount": "Monetary amount submitted in a technician bid.",
    "bid_status": "Status of the submitted bid.",
    "submitted_at": "Timestamp when the bid was submitted.",
    "event_id": "Unique identifier assigned to an operational event.",
    "event_type": "Type of operational event.",
    "event_timestamp": "Timestamp when the operational event occurred.",
    "event_source": "Source that recorded the operational event.",
    "first_bid_received_at": "Timestamp of the first recorded bid for the work order.",
    "first_bid_submitted_at": "Timestamp when the first bid was submitted.",
    "last_bid_submitted_at": "Timestamp when the latest bid was submitted.",
    "assigned_at": "Timestamp when a technician was assigned.",
    "checked_in_at": "Timestamp when the technician checked in.",
    "completed_at": "Timestamp when the work order was completed.",
    "cancelled_at": "Timestamp when the work order was cancelled.",
    "time_to_assign_minutes": "Elapsed time from work-order creation to technician assignment, in minutes.",
    "time_to_checkin_minutes": "Elapsed time from work-order creation to technician check-in, in minutes.",
    "time_to_complete_minutes": "Elapsed time from work-order creation to completion, in minutes.",
    "total_bid_count": "Total number of bids received.",
    "unique_bidding_technicians": "Number of distinct technicians who submitted bids.",
    "accepted_bid_count": "Number of accepted bids.",
    "rejected_bid_count": "Number of rejected bids.",
    "submitted_bid_count": "Number of bids with submitted status.",
    "withdrawn_bid_count": "Number of withdrawn bids.",
    "average_bid_amount": "Average monetary amount across recorded bids.",
    "minimum_bid_amount": "Lowest recorded bid amount.",
    "maximum_bid_amount": "Highest recorded bid amount.",
    "is_filled": "Indicates whether a technician was assigned.",
    "is_completed": "Indicates whether the work order was completed.",
    "is_cancelled": "Indicates whether the work order was cancelled.",
    "is_on_time_arrival": "Indicates whether check-in occurred on or before the scheduled appointment.",
    "work_order_date": "Date associated with work-order creation.",
    "total_work_orders": "Number of work orders in the reporting group.",
    "filled_work_orders": "Number of work orders with an assigned technician.",
    "unfilled_work_orders": "Number of work orders without an assigned technician.",
    "fill_rate_pct": "Percentage of work orders with an assigned technician.",
    "avg_time_to_assign_minutes": "Average time to technician assignment, in minutes.",
    "total_bids": "Total bids received in the reporting group.",
    "bid_to_order_ratio": "Total bids divided by total work orders.",
    "completed_work_orders": "Number of completed work orders.",
    "cancelled_work_orders": "Number of cancelled work orders.",
    "work_orders_with_arrival_data": "Number of work orders with usable arrival/check-in data.",
    "on_time_arrivals": "Number of work orders with on-time technician arrival.",
    "on_time_arrival_rate_pct": "On-time arrivals divided by work orders with arrival data, expressed as a percentage.",
    "avg_time_to_checkin_minutes": "Average elapsed time to technician check-in, in minutes.",
    "avg_time_to_complete_minutes": "Average elapsed time to completion, in minutes.",
}

def load_json(path):
    with path.open(encoding="utf-8") as file:
        return json.load(file)

def get_description(column_name, catalog_column, manifest_columns):
    manifest_column = manifest_columns.get(column_name, {})
    description = manifest_column.get("description")
    if description:
        return description.replace("\n", " ").strip()

    comment = catalog_column.get("comment")
    if comment:
        return comment.replace("\n", " ").strip()

    return COLUMN_DESCRIPTIONS.get(
        column_name,
        "Description not yet defined in the dbt documentation."
    )

def main():
    if not CATALOG_PATH.exists() or not MANIFEST_PATH.exists():
        raise FileNotFoundError(
            "Catalog or manifest not found. Run dbt docs generate first."
        )

    catalog = load_json(CATALOG_PATH)
    manifest = load_json(MANIFEST_PATH)

    sections = [
        ("Raw Source Tables", catalog.get("sources", {}), manifest.get("sources", {})),
        ("Staging Models", catalog.get("nodes", {}), manifest.get("nodes", {})),
        ("Intermediate Models", catalog.get("nodes", {}), manifest.get("nodes", {})),
        ("Dimension Models", catalog.get("nodes", {}), manifest.get("nodes", {})),
        ("Fact Models", catalog.get("nodes", {}), manifest.get("nodes", {})),
        ("Reporting Models", catalog.get("nodes", {}), manifest.get("nodes", {})),
    ]

    model_groups = {
        "Raw Source Tables": lambda name: name.startswith("raw_"),
        "Staging Models": lambda name: name.startswith("stg_"),
        "Intermediate Models": lambda name: name.startswith("int_"),
        "Dimension Models": lambda name: name.startswith("dim_"),
        "Fact Models": lambda name: name.startswith("fct_"),
        "Reporting Models": lambda name: name.startswith("mart_"),
    }

    lines = [
        "# PEX Marketplace Analytics — Data Dictionary",
        "",
        "## 1. Project Overview",
        "",
        "This document describes the synthetic PEX field-services marketplace analytics dataset and its dbt transformation models.",
        "",
        "The data is synthetic and represents a fictional marketplace scenario. It does not describe actual company operations.",
        "",
        "## 2. Data Architecture",
        "",
        "The project follows a layered analytics engineering architecture:",
        "",
        "1. **Raw:** Source CSV data loaded into DuckDB.",
        "2. **Staging:** Source-aligned views created using dbt.",
        "3. **Intermediate:** Enrichment and business-event aggregations.",
        "4. **Marts:** Dimensions, fact table, and reporting models.",
        "",
        "## 3. Dataset and Column Reference",
        "",
    ]

    dataset_count = 0
    column_count = 0
    undocumented_count = 0

    for section_name, entries, manifest_entries in sections:
        lines.extend([f"### {section_name}", ""])
        predicate = model_groups[section_name]

        selected = []
        for unique_id, item in entries.items():
            name = item.get("metadata", {}).get("name", "")
            if predicate(name):
                selected.append((name, unique_id, item))

        for name, unique_id, item in sorted(selected):
            dataset_count += 1
            metadata = item.get("metadata", {})
            columns = item.get("columns", {})
            manifest_item = manifest_entries.get(unique_id, {})
            manifest_columns = manifest_item.get("columns", {})

            description = manifest_item.get("description") or "Description not yet added to the dbt model documentation."
            grain, key = TABLE_METADATA.get(
                name,
                ("Grain not yet documented.", "Not specified")
            )

            lines.extend([
                f"#### `{name}`",
                "",
                f"**Description:** {description}",
                "",
                f"**Grain:** {grain}",
                "",
                f"**Logical key / identifier:** `{key}`",
                "",
                f"**Database object:** {metadata.get('type', 'Not specified')}",
                "",
                "| Column | Data type | Description |",
                "|---|---|---|",
            ])

            for column_name, column_info in sorted(
                columns.items(),
                key=lambda pair: pair[1].get("index", 0)
            ):
                column_count += 1
                column_description = get_description(
                    column_name, column_info, manifest_columns
                )
                if column_description.startswith("Description not yet"):
                    undocumented_count += 1

                data_type = column_info.get("type", "Not specified")
                lines.append(
                    f"| `{column_name}` | {data_type} | {column_description} |"
                )

            lines.append("")

    lines.extend([
        "## 4. Key Performance Indicator Definitions",
        "",
        "| KPI | Definition |",
        "|---|---|",
        "| Fill Rate | Filled work orders divided by total work orders, multiplied by 100. |",
        "| Time-to-Assign | Average elapsed minutes between work-order creation and technician assignment, for orders with both timestamps. |",
        "| Bid-to-Order Ratio | Total bids divided by total work orders. |",
        "| On-Time Arrival Rate | On-time arrivals divided by work orders with arrival data, multiplied by 100. |",
        "| GMV | Sum of recorded actual work-order values. In this dataset, actual values are recorded for completed work orders. |",
        "",
        "## 5. Data Quality Notes",
        "",
        "The synthetic source data intentionally includes:",
        "",
        "- One duplicate work-order record.",
        "- One duplicate work-order event.",
        "- One missing buyer region.",
        "- One missing bid amount.",
        "- One invalid work-order category.",
        "",
        "Staging models preserve source records. Downstream dimensional models deduplicate work orders where required.",
        "",
        "## 6. Keys, Relationships, and Constraints",
        "",
        "Identifiers and relationships in this document describe the logical data model. They should not be interpreted as database-enforced primary-key or foreign-key constraints unless explicitly implemented as such.",
        "",
        "dbt tests validate selected uniqueness, not-null, relationship, and business-rule conditions. Refer to the dbt project documentation for the individual test definitions.",
        "",
        "## 7. Documentation Coverage",
        "",
        f"- Datasets documented: **{dataset_count}**",
        f"- Physical columns inventoried: **{column_count}**",
        f"- Columns with descriptions still requiring dbt documentation: **{undocumented_count}**",
        "",
        "Column types are taken from the generated dbt catalog. Descriptions are taken from dbt documentation, catalog comments, or the generator's curated descriptions. Remaining undocumented descriptions are explicitly identified.",
        "",
    ])

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print("DATA DICTIONARY GENERATION")
    print("----------------------------------------")
    print(f"Datasets documented: {dataset_count}")
    print(f"Physical columns documented: {column_count}")
    print(f"Columns needing descriptions: {undocumented_count}")
    print(f"Output: {OUTPUT_PATH}")
    print("Status: SUCCESS")

if __name__ == "__main__":
    main()
