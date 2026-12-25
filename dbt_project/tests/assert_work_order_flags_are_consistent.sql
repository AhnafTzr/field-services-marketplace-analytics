/*
Test: assert_work_order_flags_are_consistent

Purpose:
Ensure derived work-order indicators agree
with their underlying operational attributes.
*/

SELECT *
FROM {{ ref('fct_work_orders') }}

WHERE

    -- Assignment flag consistency
    is_filled != CASE
        WHEN assigned_technician_id IS NOT NULL THEN 1
        ELSE 0
    END

    OR

    -- Completion flag consistency
    is_completed != CASE
        WHEN completed_at IS NOT NULL THEN 1
        ELSE 0
    END

    OR

    -- Cancellation flag consistency
    is_cancelled != CASE
        WHEN cancelled_at IS NOT NULL THEN 1
        ELSE 0
    END

    OR

    -- On-time arrival consistency
    (
        checked_in_at IS NOT NULL
        AND scheduled_at IS NOT NULL
        AND is_on_time_arrival != CASE
            WHEN checked_in_at <= scheduled_at THEN 1
            ELSE 0
        END
    )