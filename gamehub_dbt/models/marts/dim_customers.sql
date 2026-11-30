
{{ config(materialized='table') }}

select
customer_id,
signup_at,
country,
acquisition_channel,
non_existing_column,
from {{ ref('stg_customers') }}
