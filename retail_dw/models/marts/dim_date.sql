{{ config(materialized='table') }}

with date_spine as (
    select
        dateadd(day, seq4(), '2024-01-01'::date) as full_date
    from table(generator(rowcount => 366))
)

select
    to_number(to_char(full_date, 'YYYYMMDD'))            as date_key,
    full_date,
    year(full_date)                                       as year,
    quarter(full_date)                                    as quarter,
    month(full_date)                                      as month,
    monthname(full_date)                                  as month_name,
    weekofyear(full_date)                                 as week,
    dayofweek(full_date)                                  as day_of_week,
    dayname(full_date)                                    as day_name,
    iff(dayofweek(full_date) in (0,6), true, false)       as is_weekend
from date_spine