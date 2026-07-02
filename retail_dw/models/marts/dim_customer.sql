{{ config(materialized='table') }}

select
    customer_id                          as customer_key,
    customer_id,
    first_name,
    last_name,
    email,
    city,
    gender,
    age,
    registration_date
from retail_dw.staging.stg_customers