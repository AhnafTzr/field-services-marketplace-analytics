/*
Model: dim_work_orders

Purpose:
Create a comprehensive work-order dimension
with buyer, technician, event, and bidding attributes.

Grain:
One row per work order.

Business use cases:
- Work-order segmentation
- Marketplace liquidity analysis
- Service delivery analysis
- Bid competition analysis
- Financial analysis
*/

WITH work_orders AS (

    SELECT *
    FROM {{ ref('int_work_orders_enriched') }}

),

event_metrics AS (

    SELECT *
    FROM {{ ref('int_work_order_event_metrics') }}

),

bid_metrics AS (

    SELECT *
    FROM {{ ref('int_work_order_bid_metrics') }}

),

deduplicated_work_orders AS (

    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY work_order_id
            ORDER BY created_at DESC
        ) AS row_num

    FROM work_orders

),

final AS (

    SELECT
        wo.work_order_id,

        wo.buyer_id,
        wo.buyer_name,
        wo.buyer_region,

        wo.assigned_technician_id,
        wo.technician_name,
        wo.technician_primary_category,
        wo.technician_hourly_rate,
        wo.technician_is_active,

        wo.category,
        wo.work_order_region,

        wo.created_at,
        wo.scheduled_at,
        wo.status,

        wo.estimated_value,
        wo.actual_value,

        em.first_bid_received_at,
        em.assigned_at,
        em.checked_in_at,
        em.completed_at,
        em.cancelled_at,

        em.time_to_assign_minutes,
        em.time_to_checkin_minutes,
        em.time_to_complete_minutes,

        bm.total_bid_count,
        bm.unique_bidding_technicians,
        bm.accepted_bid_count,
        bm.rejected_bid_count,
        bm.submitted_bid_count,
        bm.withdrawn_bid_count,

        bm.average_bid_amount,
        bm.minimum_bid_amount,
        bm.maximum_bid_amount

    FROM deduplicated_work_orders AS wo

    LEFT JOIN event_metrics AS em
        ON wo.work_order_id = em.work_order_id

    LEFT JOIN bid_metrics AS bm
        ON wo.work_order_id = bm.work_order_id

    WHERE wo.row_num = 1

)

SELECT *
FROM final