SELECT
    work_order_id,
    buyer_id,
    assigned_technician_id,
    category,
    region,
    created_at,
    scheduled_at,
    status,
    estimated_value,
    actual_value
FROM {{ source('raw', 'raw_work_orders') }}