{{ config(materialized='table') }}

select
    p.product_id                                as product_key,
    p.product_id,
    p.product_name,
    p.category,
    p.retail_price,
    p.base_cost,
    p.sku,
    p.supplier,
    coalesce(c.avg_competitor_price, 0)         as avg_competitor_price,
    p.retail_price - coalesce(c.avg_competitor_price, 0) as price_vs_competitor
from retail_dw.staging.stg_products p
left join (
    select category, avg(competitor_price_pkr) as avg_competitor_price
    from retail_dw.staging.stg_competitor_prices
    group by category
) c on p.category = c.category