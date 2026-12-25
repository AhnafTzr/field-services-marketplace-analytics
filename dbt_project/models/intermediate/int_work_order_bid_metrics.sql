/*
Model: int_work_order_bid_metrics

Purpose:
Aggregate technician bidding activity at work-order level.

Business use cases:
- Bid-to-Order Ratio
- Marketplace competition analysis
- Bid acceptance analysis
- Bid value analysis

Grain:
One row per work_order_id with at least one bid.
*/

WITH bids AS (

    SELECT *
    FROM {{ ref('stg_bids') }}

),

bid_metrics AS (

    SELECT
        work_order_id,

        COUNT(*) AS total_bid_count,

        COUNT(DISTINCT technician_id) AS unique_bidding_technicians,

        SUM(
            CASE
                WHEN bid_status = 'accepted' THEN 1
                ELSE 0
            END
        ) AS accepted_bid_count,

        SUM(
            CASE
                WHEN bid_status = 'rejected' THEN 1
                ELSE 0
            END
        ) AS rejected_bid_count,

        SUM(
            CASE
                WHEN bid_status = 'submitted' THEN 1
                ELSE 0
            END
        ) AS submitted_bid_count,

        SUM(
            CASE
                WHEN bid_status = 'withdrawn' THEN 1
                ELSE 0
            END
        ) AS withdrawn_bid_count,

        AVG(bid_amount) AS average_bid_amount,

        MIN(bid_amount) AS minimum_bid_amount,

        MAX(bid_amount) AS maximum_bid_amount,

        MIN(submitted_at) AS first_bid_submitted_at,

        MAX(submitted_at) AS last_bid_submitted_at

    FROM bids

    GROUP BY work_order_id

)

SELECT *
FROM bid_metrics