/*
Model: int_work_orders_enriched

Purpose:
Enrich work-order records with buyer and technician attributes.

Sources:
- stg_work_orders
- stg_buyers
- stg_technicians

Business use cases:
- Marketplace liquidity analysis
- Work-order assignment analysis
- Service delivery analysis
- Work-order financial analysis

Note:
This model intentionally retains duplicate work-order records.
Deduplication will be handled in a subsequent transformation.
*/

WITH work_orders AS (

    SELECT *
    FROM {{ ref('stg_work_orders') }}

),

buyers AS (

    SELECT *
    FROM {{ ref('stg_buyers') }}

),

technicians AS (

    SELECT *
    FROM {{ ref('stg_technicians') }}

),

enriched AS (

    SELECT
        wo.work_order_id,
        wo.buyer_id,
        b.buyer_name,
        b.region AS buyer_region,

        wo.assigned_technician_id,
        t.technician_name,
        t.primary_category AS technician_primary_category,
        t.hourly_rate AS technician_hourly_rate,
        t.is_active AS technician_is_active,

        wo.category,
        wo.region AS work_order_region,
        wo.created_at,
        wo.scheduled_at,
        wo.status,
        wo.estimated_value,
        wo.actual_value

    FROM work_orders AS wo

    LEFT JOIN buyers AS b
        ON wo.buyer_id = b.buyer_id

    LEFT JOIN technicians AS t
        ON wo.assigned_technician_id = t.technician_id

)

SELECT *
FROM enriched
