/*
Test: assert_work_order_financial_values_are_valid

Purpose:
Identify invalid negative financial values
in work-order records.
*/

SELECT *
FROM {{ ref('fct_work_orders') }}

WHERE

    (
        estimated_value IS NOT NULL
        AND estimated_value < 0
    )

    OR

    (
        actual_value IS NOT NULL
        AND actual_value < 0
    )

    OR

    (
        average_bid_amount IS NOT NULL
        AND average_bid_amount < 0
    )

    OR

    (
        minimum_bid_amount IS NOT NULL
        AND minimum_bid_amount < 0
    )

    OR

    (
        maximum_bid_amount IS NOT NULL
        AND maximum_bid_amount < 0
    )