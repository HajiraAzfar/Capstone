{{ config(materialized='table') }}

select
    i.item_id                                                    as sale_id,
    o.order_id,
    c.customer_key,
    p.product_key,
    d.date_key,
    o.order_status,
    i.quantity,
    round(i.line_total * (1 - o.discount_pct / 100), 2)         as revenue,
    round(
        (i.line_total * (1 - o.discount_pct / 100))
        - (i.unit_cost * i.quantity), 2)                         as margin,
    round(p.price_vs_competitor, 2)                              as competitor_price_delta

from retail_dw.staging.stg_order_items  i
join retail_dw.staging.stg_orders       o  on i.order_id    = o.order_id
join {{ ref('dim_customer') }}           c  on o.customer_id = c.customer_id
join {{ ref('dim_product') }}            p  on i.product_id  = p.product_id
join {{ ref('dim_date') }}               d  on o.order_date  = d.full_date