# PEX Marketplace Analytics — Data Dictionary

## 1. Project Overview

This document describes the synthetic PEX field-services marketplace analytics dataset and its dbt transformation models.

The data is synthetic and represents a fictional marketplace scenario. It does not describe actual company operations.

## 2. Data Architecture

The project follows a layered analytics engineering architecture:

1. **Raw:** Source CSV data loaded into DuckDB.
2. **Staging:** Source-aligned views created using dbt.
3. **Intermediate:** Enrichment and business-event aggregations.
4. **Marts:** Dimensions, fact table, and reporting models.

## 3. Dataset and Column Reference

### Raw Source Tables

#### `raw_bids`

**Description:** Technician bids submitted against work orders.

**Grain:** One row per source bid record.

**Logical key / identifier:** `bid_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `bid_id` | VARCHAR | Unique identifier assigned to a bid. |
| `work_order_id` | VARCHAR | Unique identifier assigned to a work order. |
| `technician_id` | VARCHAR | Unique identifier for a technician. |
| `bid_amount` | DOUBLE | Monetary amount submitted in a technician bid. |
| `bid_status` | VARCHAR | Status of the submitted bid. |
| `submitted_at` | TIMESTAMP | Timestamp when the bid was submitted. |

#### `raw_buyers`

**Description:** Buyer companies registered on the marketplace.

**Grain:** One row per source buyer record.

**Logical key / identifier:** `buyer_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `buyer_id` | VARCHAR | Unique identifier for a buyer. |
| `buyer_name` | VARCHAR | Name of the buyer company. |
| `industry` | VARCHAR | Industry in which the buyer operates. |
| `region` | VARCHAR | Operational region associated with the record. |
| `created_at` | TIMESTAMP | Timestamp when the work order or source record was created. |

#### `raw_technicians`

**Description:** Technicians providing marketplace services.

**Grain:** One row per source technician record.

**Logical key / identifier:** `technician_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `technician_id` | VARCHAR | Unique identifier for a technician. |
| `technician_name` | VARCHAR | Name of the technician. |
| `primary_category` | VARCHAR | Technician's primary service category. |
| `region` | VARCHAR | Operational region associated with the record. |
| `hourly_rate` | DOUBLE | Technician's hourly service rate. |
| `is_active` | BOOLEAN | Indicates whether the technician is active. |

#### `raw_work_order_events`

**Description:** Operational event history for work orders.

**Grain:** One row per source work-order event; includes the deliberate duplicate.

**Logical key / identifier:** `event_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `event_id` | VARCHAR | Unique identifier assigned to an operational event. |
| `work_order_id` | VARCHAR | Unique identifier assigned to a work order. |
| `event_type` | VARCHAR | Type of operational event. |
| `event_timestamp` | TIMESTAMP | Timestamp when the operational event occurred. |
| `event_source` | VARCHAR | Source that recorded the operational event. |

#### `raw_work_orders`

**Description:** Service requests posted by buyers.

**Grain:** One row per source work-order record; includes the deliberate duplicate.

**Logical key / identifier:** `work_order_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Unique identifier assigned to a work order. |
| `buyer_id` | VARCHAR | Unique identifier for a buyer. |
| `assigned_technician_id` | VARCHAR | Identifier of the technician assigned to the work order; may be null. |
| `category` | VARCHAR | Service category requested for the work order. |
| `region` | VARCHAR | Operational region associated with the record. |
| `created_at` | TIMESTAMP | Timestamp when the work order or source record was created. |
| `scheduled_at` | TIMESTAMP | Scheduled service appointment timestamp. |
| `status` | VARCHAR | Current or final work-order status. |
| `estimated_value` | DOUBLE | Estimated monetary value of the work order. |
| `actual_value` | DOUBLE | Recorded actual monetary value of the work order. |

### Staging Models

#### `stg_bids`

**Description:** Staging model for technician bids submitted against marketplace work orders.


**Grain:** One row per raw bid record.

**Logical key / identifier:** `bid_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `bid_id` | VARCHAR | Unique identifier for each bid. |
| `work_order_id` | VARCHAR | Work order associated with the bid. |
| `technician_id` | VARCHAR | Technician who submitted the bid. |
| `bid_amount` | DOUBLE | Amount quoted by the technician. |
| `bid_status` | VARCHAR | Current status of the submitted bid. |
| `submitted_at` | TIMESTAMP | Timestamp when the bid was submitted. |

#### `stg_buyers`

**Description:** Staging model for buyer companies. Selects and standardizes raw buyer records from the operational source table.


**Grain:** One row per raw buyer record.

**Logical key / identifier:** `buyer_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `buyer_id` | VARCHAR | Unique identifier for each buyer company. |
| `buyer_name` | VARCHAR | Name of the buyer company. |
| `region` | VARCHAR | Geographic region associated with the buyer. |
| `created_at` | TIMESTAMP | Timestamp when the buyer registered. |

#### `stg_technicians`

**Description:** Staging model for marketplace technicians. Provides standardized technician attributes and service capabilities.


**Grain:** One row per raw technician record.

**Logical key / identifier:** `technician_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `technician_id` | VARCHAR | Unique identifier for each technician. |
| `technician_name` | VARCHAR | Name of the technician. |
| `primary_category` | VARCHAR | Primary service category of the technician. |
| `hourly_rate` | DOUBLE | Technician's hourly service rate. |
| `is_active` | BOOLEAN | Indicates whether the technician is active. |

#### `stg_work_order_events`

**Description:** Staging model for work-order lifecycle events. Provides standardized event records used to calculate assignment, arrival, completion, and cancellation metrics.


**Grain:** One row per raw event record.

**Logical key / identifier:** `event_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `event_id` | VARCHAR | Unique identifier for each operational event. |
| `work_order_id` | VARCHAR | Work order associated with the event. |
| `event_type` | VARCHAR | Type of lifecycle event recorded. |
| `event_timestamp` | TIMESTAMP | Timestamp when the event occurred. |
| `event_source` | VARCHAR | Source system or process that generated the event. |

#### `stg_work_orders`

**Description:** Staging model for buyer service requests. Contains work-order details, assignment information, scheduling attributes, and financial values.


**Grain:** One row per raw work-order record; duplicates are retained.

**Logical key / identifier:** `work_order_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Unique identifier for each work order. |
| `buyer_id` | VARCHAR | Identifier of the buyer who created the work order. |
| `assigned_technician_id` | VARCHAR | Identifier of the assigned technician, when available. |
| `category` | VARCHAR | Service category requested. |
| `region` | VARCHAR | Geographic region where service is required. |
| `created_at` | TIMESTAMP | Timestamp when the work order was created. |
| `scheduled_at` | TIMESTAMP | Scheduled service appointment timestamp. |
| `status` | VARCHAR | Current operational status of the work order. |
| `estimated_value` | DOUBLE | Estimated monetary value of the work order. |
| `actual_value` | DOUBLE | Actual recorded monetary value of the work order. |

### Intermediate Models

#### `int_work_order_bid_metrics`

**Description:** Work-order-level aggregation of technician bidding activity, bid statuses, bid amounts, and submission timestamps.


**Grain:** One row per work order with at least one bid.

**Logical key / identifier:** `work_order_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Work-order identifier at this model's grain. |
| `total_bid_count` | BIGINT | Total number of bids received for the work order. |
| `unique_bidding_technicians` | BIGINT | Number of distinct technicians who submitted bids. |
| `accepted_bid_count` | HUGEINT | Number of bids with accepted status. |
| `rejected_bid_count` | HUGEINT | Number of bids with rejected status. |
| `submitted_bid_count` | HUGEINT | Number of bids with submitted status. |
| `withdrawn_bid_count` | HUGEINT | Number of bids with withdrawn status. |
| `average_bid_amount` | DOUBLE | Average of non-null bid amounts. |
| `minimum_bid_amount` | DOUBLE | Minimum non-null bid amount. |
| `maximum_bid_amount` | DOUBLE | Maximum non-null bid amount. |
| `first_bid_submitted_at` | TIMESTAMP | Earliest bid submission timestamp for the work order. |
| `last_bid_submitted_at` | TIMESTAMP | Latest bid submission timestamp for the work order. |

#### `int_work_order_event_metrics`

**Description:** Aggregated work-order event timestamps and operational duration metrics derived from event history.


**Grain:** One row per distinct work order with aggregated event timestamps.

**Logical key / identifier:** `work_order_id`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Unique work-order identifier at this model's grain. |
| `created_at` | TIMESTAMP | Earliest recorded work-order creation timestamp. |
| `first_bid_received_at` | TIMESTAMP | Earliest recorded timestamp when a bid was received. |
| `assigned_at` | TIMESTAMP | Earliest recorded technician assignment timestamp. |
| `checked_in_at` | TIMESTAMP | Earliest recorded technician check-in timestamp. |
| `completed_at` | TIMESTAMP | Earliest recorded work-order completion timestamp. |
| `cancelled_at` | TIMESTAMP | Earliest recorded work-order cancellation timestamp. |
| `time_to_assign_minutes` | BIGINT | Elapsed minutes between work-order creation and assignment. |
| `time_to_checkin_minutes` | BIGINT | Elapsed minutes between assignment and technician check-in. |
| `time_to_complete_minutes` | BIGINT | Elapsed minutes between work-order creation and completion. |

#### `int_work_orders_enriched`

**Description:** Enriched work-order dataset combining work-order, buyer, and technician information. Retains duplicate work-order records for downstream data-quality handling.


**Grain:** One row per source work-order record, including duplicates.

**Logical key / identifier:** `work_order_id (not unique)`

**Database object:** VIEW

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Work-order identifier. Duplicate records may be present. |
| `buyer_id` | VARCHAR | Identifier of the buyer who created the work order. |
| `buyer_name` | VARCHAR | Name of the buyer company. |
| `buyer_region` | VARCHAR | Region associated with the buyer. |
| `assigned_technician_id` | VARCHAR | Identifier of the assigned technician. Null when unassigned. |
| `technician_name` | VARCHAR | Name of the assigned technician. Null when unassigned. |
| `technician_primary_category` | VARCHAR | Primary service category of the assigned technician. |
| `technician_hourly_rate` | DOUBLE | Hourly rate of the assigned technician. |
| `technician_is_active` | BOOLEAN | Indicates whether the assigned technician is active. |
| `category` | VARCHAR | Service category requested by the buyer. |
| `work_order_region` | VARCHAR | Region in which the work order is to be delivered. |
| `created_at` | TIMESTAMP | Timestamp when the work order or source record was created. |
| `scheduled_at` | TIMESTAMP | Scheduled service appointment timestamp. |
| `status` | VARCHAR | Current operational status of the work order. |
| `estimated_value` | DOUBLE | Estimated monetary value of the work order. |
| `actual_value` | DOUBLE | Actual monetary value recorded for the work order. |

### Dimension Models

#### `dim_buyers`

**Description:** Buyer dimension containing one record per buyer, including company name, region, and registration date.


**Grain:** One row per unique buyer.

**Logical key / identifier:** `buyer_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `buyer_id` | VARCHAR | Unique identifier for each buyer. |
| `buyer_name` | VARCHAR | Name of the buyer company. |
| `region` | VARCHAR | Operational region associated with the record. |
| `buyer_created_at` | TIMESTAMP | Timestamp when the buyer was registered. |

#### `dim_technicians`

**Description:** Technician dimension containing one record per technician, including service category, hourly rate, and active status.


**Grain:** One row per unique technician.

**Logical key / identifier:** `technician_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `technician_id` | VARCHAR | Unique identifier for each technician. |
| `technician_name` | VARCHAR | Name of the technician. |
| `primary_category` | VARCHAR | Technician's primary service category. |
| `hourly_rate` | DOUBLE | Technician's hourly service rate. |
| `is_active` | BOOLEAN | Indicates whether the technician is active. |

#### `dim_work_orders`

**Description:** Comprehensive work-order dimension containing one record per work order, enriched with buyer, technician, event, bidding, operational, and financial attributes.


**Grain:** One row per unique work order after deduplication.

**Logical key / identifier:** `work_order_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Unique identifier for each work order. |
| `buyer_id` | VARCHAR | Buyer associated with the work order. |
| `buyer_name` | VARCHAR | Name of the buyer company. |
| `buyer_region` | VARCHAR | Region associated with the buyer. |
| `assigned_technician_id` | VARCHAR | Technician assigned to the work order. |
| `technician_name` | VARCHAR | Name of the technician. |
| `technician_primary_category` | VARCHAR | Primary service category of the assigned technician. |
| `technician_hourly_rate` | DOUBLE | Hourly rate of the assigned technician. |
| `technician_is_active` | BOOLEAN | Indicates whether the assigned technician is active. |
| `category` | VARCHAR | Service category of the work order. |
| `work_order_region` | VARCHAR | Region in which the work order is to be delivered. |
| `created_at` | TIMESTAMP | Timestamp when the work order or source record was created. |
| `scheduled_at` | TIMESTAMP | Scheduled service appointment timestamp. |
| `status` | VARCHAR | Current operational status of the work order. |
| `estimated_value` | DOUBLE | Estimated financial value of the work order. |
| `actual_value` | DOUBLE | Actual financial value of the work order. |
| `first_bid_received_at` | TIMESTAMP | Timestamp of the first recorded bid for the work order. |
| `assigned_at` | TIMESTAMP | Timestamp when a technician was assigned. |
| `checked_in_at` | TIMESTAMP | Timestamp when the technician checked in. |
| `completed_at` | TIMESTAMP | Timestamp when the work order was completed. |
| `cancelled_at` | TIMESTAMP | Timestamp when the work order was cancelled. |
| `time_to_assign_minutes` | BIGINT | Elapsed time from work-order creation to technician assignment, in minutes. |
| `time_to_checkin_minutes` | BIGINT | Elapsed time from work-order creation to technician check-in, in minutes. |
| `time_to_complete_minutes` | BIGINT | Elapsed time from work-order creation to completion, in minutes. |
| `total_bid_count` | BIGINT | Total number of bids received. |
| `unique_bidding_technicians` | BIGINT | Number of distinct technicians who submitted bids. |
| `accepted_bid_count` | HUGEINT | Number of accepted bids. |
| `rejected_bid_count` | HUGEINT | Number of rejected bids. |
| `submitted_bid_count` | HUGEINT | Number of bids with submitted status. |
| `withdrawn_bid_count` | HUGEINT | Number of withdrawn bids. |
| `average_bid_amount` | DOUBLE | Average monetary amount across recorded bids. |
| `minimum_bid_amount` | DOUBLE | Lowest recorded bid amount. |
| `maximum_bid_amount` | DOUBLE | Highest recorded bid amount. |

### Fact Models

#### `fct_work_orders`

**Description:** Central work-order fact table containing one record per unique work order. Supports marketplace liquidity, service delivery, bidding, and financial analysis.


**Grain:** One row per unique work order; central operational fact table.

**Logical key / identifier:** `work_order_id`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `work_order_id` | VARCHAR | Unique work-order identifier. |
| `buyer_id` | VARCHAR | Buyer associated with the work order. |
| `assigned_technician_id` | VARCHAR | Assigned technician, if available. |
| `category` | VARCHAR | Service category requested for the work order. |
| `work_order_region` | VARCHAR | Region in which the work order is to be delivered. |
| `status` | VARCHAR | Current or final work-order status. |
| `created_at` | TIMESTAMP | Timestamp when the work order or source record was created. |
| `scheduled_at` | TIMESTAMP | Scheduled service appointment timestamp. |
| `first_bid_received_at` | TIMESTAMP | Timestamp of the first recorded bid for the work order. |
| `assigned_at` | TIMESTAMP | Timestamp when a technician was assigned. |
| `checked_in_at` | TIMESTAMP | Timestamp when the technician checked in. |
| `completed_at` | TIMESTAMP | Timestamp when the work order was completed. |
| `cancelled_at` | TIMESTAMP | Timestamp when the work order was cancelled. |
| `estimated_value` | DOUBLE | Estimated monetary value of the work order. |
| `actual_value` | DOUBLE | Actual financial value of the work order. |
| `total_bid_count` | BIGINT | Number of bids submitted against the work order. |
| `unique_bidding_technicians` | BIGINT | Number of distinct technicians who submitted bids. |
| `accepted_bid_count` | HUGEINT | Number of accepted bids. |
| `rejected_bid_count` | HUGEINT | Number of rejected bids. |
| `submitted_bid_count` | HUGEINT | Number of bids with submitted status. |
| `withdrawn_bid_count` | HUGEINT | Number of withdrawn bids. |
| `average_bid_amount` | DOUBLE | Average monetary amount across recorded bids. |
| `minimum_bid_amount` | DOUBLE | Lowest recorded bid amount. |
| `maximum_bid_amount` | DOUBLE | Highest recorded bid amount. |
| `time_to_assign_minutes` | BIGINT | Minutes between work-order creation and assignment. |
| `time_to_checkin_minutes` | BIGINT | Elapsed time from work-order creation to technician check-in, in minutes. |
| `time_to_complete_minutes` | BIGINT | Elapsed time from work-order creation to completion, in minutes. |
| `is_filled` | INTEGER | 1 when a technician is assigned, otherwise 0. |
| `is_completed` | INTEGER | 1 when a completion timestamp exists. |
| `is_cancelled` | INTEGER | 1 when a cancellation timestamp exists. |
| `is_on_time_arrival` | INTEGER | 1 when check-in occurs on or before the scheduled time, 0 when late, and NULL when arrival data is unavailable. |

### Reporting Models

#### `mart_marketplace_liquidity`

**Description:** Business-facing marketplace liquidity reporting table. Contains daily work-order metrics grouped by service category and work-order region. Supports fill-rate, assignment-time, and bid-to-order analysis.


**Grain:** One row per work-order date, category, and region.

**Logical key / identifier:** `work_order_date + category + work_order_region`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `work_order_date` | DATE | Date when the work order was created. |
| `category` | VARCHAR | Service category such as Networking, POS, or Cabling. |
| `work_order_region` | VARCHAR | Geographic region associated with the work order. |
| `total_work_orders` | BIGINT | Total work orders within the reporting group. |
| `filled_work_orders` | HUGEINT | Number of work orders with an assigned technician. |
| `unfilled_work_orders` | HUGEINT | Number of work orders without an assigned technician. |
| `fill_rate_pct` | DOUBLE | Percentage of work orders with an assigned technician. |
| `avg_time_to_assign_minutes` | DOUBLE | Average minutes between work-order creation and assignment. |
| `total_bids` | HUGEINT | Total technician bids received within the reporting group. |
| `bid_to_order_ratio` | DOUBLE | Average number of bids per work order within the reporting group. |

#### `mart_service_delivery`

**Description:** Business-facing service delivery reporting table. Contains daily completion, cancellation, arrival, and service delivery metrics grouped by category and work-order region.


**Grain:** One row per work-order date, category, and region.

**Logical key / identifier:** `work_order_date + category + work_order_region`

**Database object:** BASE TABLE

| Column | Data type | Description |
|---|---|---|
| `work_order_date` | DATE | Date when the work order was created. |
| `category` | VARCHAR | Service category such as Networking, POS, or Cabling. |
| `work_order_region` | VARCHAR | Geographic region associated with the work order. |
| `total_work_orders` | BIGINT | Total work orders within the reporting group. |
| `completed_work_orders` | HUGEINT | Number of work orders with a recorded completion event. |
| `cancelled_work_orders` | HUGEINT | Number of work orders with a recorded cancellation event. |
| `work_orders_with_arrival_data` | HUGEINT | Number of work orders with recorded arrival data. |
| `on_time_arrivals` | HUGEINT | Number of work orders where technician arrival was on time. |
| `on_time_arrival_rate_pct` | DOUBLE | Percentage of work orders with arrival data where the technician arrived on or before the scheduled time. |
| `avg_time_to_checkin_minutes` | DOUBLE | Average minutes between work-order creation and technician check-in. |
| `avg_time_to_complete_minutes` | DOUBLE | Average minutes between work-order creation and completion. |

## 4. Key Performance Indicator Definitions

| KPI | Definition |
|---|---|
| Fill Rate | Filled work orders divided by total work orders, multiplied by 100. |
| Time-to-Assign | Average elapsed minutes between work-order creation and technician assignment, for orders with both timestamps. |
| Bid-to-Order Ratio | Total bids divided by total work orders. |
| On-Time Arrival Rate | On-time arrivals divided by work orders with arrival data, multiplied by 100. |
| GMV | Sum of recorded actual work-order values. In this dataset, actual values are recorded for completed work orders. |

## 5. Data Quality Notes

The synthetic source data intentionally includes:

- One duplicate work-order record.
- One duplicate work-order event.
- One missing buyer region.
- One missing bid amount.
- One invalid work-order category.

Staging models preserve source records. Downstream dimensional models deduplicate work orders where required.

## 6. Keys, Relationships, and Constraints

Identifiers and relationships in this document describe the logical data model. They should not be interpreted as database-enforced primary-key or foreign-key constraints unless explicitly implemented as such.

dbt tests validate selected uniqueness, not-null, relationship, and business-rule conditions. Refer to the dbt project documentation for the individual test definitions.

## 7. Documentation Coverage

- Datasets documented: **19**
- Physical columns inventoried: **194**
- Columns with descriptions still requiring dbt documentation: **0**

Column types are taken from the generated dbt catalog. Descriptions are taken from dbt documentation, catalog comments, or the generator's curated descriptions. Remaining undocumented descriptions are explicitly identified.
