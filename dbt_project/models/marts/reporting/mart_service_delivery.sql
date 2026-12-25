
/*
Model: mart_service_delivery

Purpose:
Provide business-facing service delivery KPIs.

Grain:
One row per work-order date, category, and region.

Business use cases:
- On-time arrival rate
- Work-order completion monitoring
- Cancellation monitoring
- Technician service delivery performance

Metric definitions:
- On-Time Arrival Rate =
  On-Time Arrivals / Work Orders With Arrival Data
*/

WITH work_orders AS (

    SELECT *
    FROM {{ ref('fct_work_orders') }}

),

service_metrics AS (

    SELECT
        CAST(created_at AS DATE) AS work_order_date,

        category,
        work_order_region,

        COUNT(*) AS total_work_orders,

        SUM(is_completed) AS completed_work_orders,

        SUM(is_cancelled) AS cancelled_work_orders,

        SUM(
            CASE
                WHEN is_on_time_arrival IS NOT NULL THEN 1
                ELSE 0
            END
        ) AS work_orders_with_arrival_data,

        SUM(
            CASE
                WHEN is_on_time_arrival = 1 THEN 1
                ELSE 0
            END
        ) AS on_time_arrivals,

        ROUND(
            100.0 * SUM(
                CASE
                    WHEN is_on_time_arrival = 1 THEN 1
                    ELSE 0
                END
            )
            / NULLIF(
                SUM(
                    CASE
                        WHEN is_on_time_arrival IS NOT NULL THEN 1
                        ELSE 0
                    END
                ),
                0
            ),
            2
        ) AS on_time_arrival_rate_pct,

        ROUND(
            AVG(time_to_checkin_minutes),
            2
        ) AS avg_time_to_checkin_minutes,

        ROUND(
            AVG(time_to_complete_minutes),
            2
        ) AS avg_time_to_complete_minutes

    FROM work_orders

    GROUP BY
        CAST(created_at AS DATE),
        category,
        work_order_region

)

SELECT *
FROM service_metrics
