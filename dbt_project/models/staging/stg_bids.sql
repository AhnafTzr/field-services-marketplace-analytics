SELECT
    bid_id,
    work_order_id,
    technician_id,
    bid_amount,
    bid_status,
    submitted_at
FROM {{ source('raw', 'raw_bids') }}