/*
Model: dim_buyers

Purpose:
Create a clean buyer dimension for marketplace analytics.

Grain:
One row per buyer.

Business use cases:
- Buyer-level performance analysis
- Regional marketplace analysis
- Work-order segmentation
*/

WITH buyers AS (

    SELECT *
    FROM {{ ref('stg_buyers') }}

),

deduplicated_buyers AS (

    SELECT
        buyer_id,
        buyer_name,
        region,
        created_at,

        ROW_NUMBER() OVER (
            PARTITION BY buyer_id
            ORDER BY created_at DESC
        ) AS row_num

    FROM buyers

)

SELECT
    buyer_id,
    buyer_name,
    region,
    created_at AS buyer_created_at

FROM deduplicated_buyers

WHERE row_num = 1