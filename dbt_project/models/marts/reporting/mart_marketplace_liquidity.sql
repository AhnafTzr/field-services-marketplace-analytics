
/*
Model: mart_marketplace_liquidity

Purpose:
Provide business-facing marketplace liquidity KPIs.

Grain:
One row per work-order date, category, and region.

Business use cases:
- Work-order fill rate
- Average time to assign
- Bid-to-order ratio
- Regional marketplace liquidity
- Service category performance

Metric definitions:
- Fill Rate = Filled Work Orders / Total Work Orders
- Average Time to Assign = Average assignment duration
- Bid-to-Order Ratio = Total Bids / Total Work Orders
*/

WITH work_orders AS (

    SELECT *
    FROM {{ ref('fct_work_orders') }}

),

liquidity_metrics AS (

    SELECT
        CAST(created_at AS DATE) AS work_order_date,

        category,
        work_order_region,

        COUNT(*) AS total_work_orders,

        SUM(is_filled) AS filled_work_orders,

        COUNT(*) - SUM(is_filled) AS unfilled_work_orders,

        ROUND(
            100.0 * SUM(is_filled) / NULLIF(COUNT(*), 0),
            2
        ) AS fill_rate_pct,

        ROUND(
            AVG(time_to_assign_minutes),
            2
        ) AS avg_time_to_assign_minutes,

        SUM(
            COALESCE(total_bid_count, 0)
        ) AS total_bids,

        ROUND(
            SUM(COALESCE(total_bid_count, 0))::DOUBLE
            / NULLIF(COUNT(*), 0),
            2
        ) AS bid_to_order_ratio

    FROM work_orders

    GROUP BY
        CAST(created_at AS DATE),
        category,
        work_order_region

)

SELECT *
FROM liquidity_metrics
