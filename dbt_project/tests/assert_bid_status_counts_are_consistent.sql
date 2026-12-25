/*
Test: assert_bid_status_counts_are_consistent

Purpose:
Ensure bid-status counts reconcile
with the total number of bids.
*/

SELECT *
FROM {{ ref('fct_work_orders') }}

WHERE

    total_bid_count IS NOT NULL

    AND total_bid_count != (
        COALESCE(accepted_bid_count, 0)
        + COALESCE(rejected_bid_count, 0)
        + COALESCE(submitted_bid_count, 0)
        + COALESCE(withdrawn_bid_count, 0)
    )