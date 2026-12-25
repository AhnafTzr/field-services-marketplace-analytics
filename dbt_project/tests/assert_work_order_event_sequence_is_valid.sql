/*
Test: assert_work_order_event_sequence_is_valid

Purpose:
Identify impossible or inconsistent work-order
event sequences.
*/

SELECT *
FROM {{ ref('fct_work_orders') }}

WHERE

    -- Assignment cannot occur before creation
    (
        assigned_at IS NOT NULL
        AND assigned_at < created_at
    )

    OR

    -- Check-in cannot occur before assignment
    (
        checked_in_at IS NOT NULL
        AND assigned_at IS NOT NULL
        AND checked_in_at < assigned_at
    )

    OR

    -- Completion cannot occur before creation
    (
        completed_at IS NOT NULL
        AND completed_at < created_at
    )

    OR

    -- Cancellation cannot occur before creation
    (
        cancelled_at IS NOT NULL
        AND cancelled_at < created_at
    )

    OR

    -- Completion and cancellation cannot both exist
    (
        completed_at IS NOT NULL
        AND cancelled_at IS NOT NULL
    )