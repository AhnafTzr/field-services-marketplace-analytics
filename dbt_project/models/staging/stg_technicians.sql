SELECT
    technician_id,
    technician_name,
    primary_category,
    hourly_rate,
    is_active
FROM {{ source('raw', 'raw_technicians') }}