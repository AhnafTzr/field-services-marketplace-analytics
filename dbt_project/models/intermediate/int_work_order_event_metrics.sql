
WITH event_timestamps AS (

    SELECT
        work_order_id,

        MIN(
            CASE
                WHEN event_type = 'created'
                THEN event_timestamp
            END
        ) AS created_at,

        MIN(
            CASE
                WHEN event_type = 'bid_received'
                THEN event_timestamp
            END
        ) AS first_bid_received_at,

        MIN(
            CASE
                WHEN event_type = 'assigned'
                THEN event_timestamp
            END
        ) AS assigned_at,

        MIN(
            CASE
                WHEN event_type = 'technician_checked_in'
                THEN event_timestamp
            END
        ) AS checked_in_at,

        MIN(
            CASE
                WHEN event_type = 'completed'
                THEN event_timestamp
            END
        ) AS completed_at,

        MIN(
            CASE
                WHEN event_type = 'cancelled'
                THEN event_timestamp
            END
        ) AS cancelled_at

    FROM {{ ref('stg_work_order_events') }}

    GROUP BY work_order_id

),

event_metrics AS (

    SELECT
        work_order_id,
        created_at,
        first_bid_received_at,
        assigned_at,
        checked_in_at,
        completed_at,
        cancelled_at,

        DATE_DIFF(
            'minute',
            created_at,
            assigned_at
        ) AS time_to_assign_minutes,

        DATE_DIFF(
            'minute',
            assigned_at,
            checked_in_at
        ) AS time_to_checkin_minutes,

        DATE_DIFF(
            'minute',
            created_at,
            completed_at
        ) AS time_to_complete_minutes

    FROM event_timestamps

)

SELECT *
FROM event_metrics
