/*
Test: assert_marketplace_liquidity_metrics_are_valid

Purpose:
Validate marketplace liquidity reporting calculations.
*/

SELECT *
FROM {{ ref('mart_marketplace_liquidity') }}

WHERE

    total_work_orders <= 0

    OR filled_work_orders < 0

    OR unfilled_work_orders < 0

    OR filled_work_orders + unfilled_work_orders
        != total_work_orders

    OR fill_rate_pct < 0

    OR fill_rate_pct > 100

    OR total_bids < 0

    OR bid_to_order_ratio < 0

    OR (
        avg_time_to_assign_minutes IS NOT NULL
        AND avg_time_to_assign_minutes < 0
    )