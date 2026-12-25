/*
Model: dim_technicians

Purpose:
Create a technician dimension for marketplace analytics.

Grain:
One row per technician.

Business use cases:
- Technician supply analysis
- Service category analysis
- Active technician monitoring
- Technician-level performance reporting
*/

WITH technicians AS (

    SELECT *
    FROM {{ ref('stg_technicians') }}

),

deduplicated_technicians AS (

    SELECT
        technician_id,
        technician_name,
        primary_category,
        hourly_rate,
        is_active,

        ROW_NUMBER() OVER (
            PARTITION BY technician_id
            ORDER BY technician_name
        ) AS row_num

    FROM technicians

)

SELECT
    technician_id,
    technician_name,
    primary_category,
    hourly_rate,
    is_active

FROM deduplicated_technicians

WHERE row_num = 1