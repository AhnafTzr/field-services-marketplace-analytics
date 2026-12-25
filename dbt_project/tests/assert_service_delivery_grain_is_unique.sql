/*
Test: assert_service_delivery_grain_is_unique

Purpose:
Ensure each date, category, and region
combination appears only once.
*/

SELECT
    work_order_date,
    category,
    work_order_region,
    COUNT(*) AS duplicate_count

FROM {{ ref('mart_service_delivery') }}

GROUP BY
    work_order_date,
    category,
    work_order_region

HAVING COUNT(*) > 1