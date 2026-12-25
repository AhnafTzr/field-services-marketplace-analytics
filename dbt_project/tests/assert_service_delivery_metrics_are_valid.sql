/*
Test: assert_service_delivery_metrics_are_valid

Purpose:
Validate service delivery reporting calculations.
*/

SELECT *
FROM {{ ref('mart_service_delivery') }}

WHERE

    total_work_orders <= 0

    OR completed_work_orders < 0

    OR cancelled_work_orders < 0

    OR completed_work_orders > total_work_orders

    OR cancelled_work_orders > total_work_orders

    OR work_orders_with_arrival_data < 0

    OR work_orders_with_arrival_data > total_work_orders

    OR on_time_arrivals < 0

    OR on_time_arrivals > work_orders_with_arrival_data

    OR (
        on_time_arrival_rate_pct IS NOT NULL
        AND (
            on_time_arrival_rate_pct < 0
            OR on_time_arrival_rate_pct > 100
        )
    )

    OR (
        avg_time_to_checkin_minutes IS NOT NULL
        AND avg_time_to_checkin_minutes < 0
    )

    OR (
        avg_time_to_complete_minutes IS NOT NULL
        AND avg_time_to_complete_minutes < 0
    )