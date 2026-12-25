SELECT
    event_id,
    work_order_id,
    event_type,
    event_timestamp,
    event_source
FROM {{ source('raw', 'raw_work_order_events') }}