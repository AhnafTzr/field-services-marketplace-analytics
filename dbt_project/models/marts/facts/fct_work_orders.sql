/*
Model: fct_work_orders

Purpose:
Create the central work-order fact table
for marketplace performance analytics.

Grain:
One row per unique work order.

Business use cases:
- Marketplace liquidity
- Work-order assignment
- Technician service delivery
- Bidding activity
- GMV analysis
*/

WITH work_orders AS (

    SELECT *
    FROM {{ ref('dim_work_orders') }}

),

fact AS (

    SELECT

        -- Dimension keys
        work_order_id,
        buyer_id,
        assigned_technician_id,

        -- Work-order attributes
        category,
        work_order_region,
        status,

        -- Date and timestamp attributes
        created_at,
        scheduled_at,
        first_bid_received_at,
        assigned_at,
        checked_in_at,
        completed_at,
        cancelled_at,

        -- Financial measures
        estimated_value,
        actual_value,

        -- Bidding measures
        total_bid_count,
        unique_bidding_technicians,
        accepted_bid_count,
        rejected_bid_count,
        submitted_bid_count,
        withdrawn_bid_count,
        average_bid_amount,
        minimum_bid_amount,
        maximum_bid_amount,

        -- Operational duration measures
        time_to_assign_minutes,
        time_to_checkin_minutes,
        time_to_complete_minutes,

        -- Derived business indicators
        CASE
            WHEN assigned_technician_id IS NOT NULL
            THEN 1
            ELSE 0
        END AS is_filled,

        CASE
            WHEN completed_at IS NOT NULL
            THEN 1
            ELSE 0
        END AS is_completed,

        CASE
            WHEN cancelled_at IS NOT NULL
            THEN 1
            ELSE 0
        END AS is_cancelled,

        CASE
            WHEN scheduled_at IS NOT NULL
                AND checked_in_at IS NOT NULL
                AND checked_in_at <= scheduled_at
            THEN 1
            WHEN scheduled_at IS NOT NULL
                AND checked_in_at IS NOT NULL
            THEN 0
            ELSE NULL
        END AS is_on_time_arrival

    FROM work_orders

)

SELECT *
FROM fact