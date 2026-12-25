SELECT
    buyer_id,
    buyer_name,
    region,
    created_at
FROM {{ source('raw', 'raw_buyers') }}