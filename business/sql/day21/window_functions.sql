CREATE OR REPLACE TEMP VIEW orders AS
SELECT *
FROM VALUES
    (1, 101, 'completed', 120.00, '2026-12-01'),
    (2, 101, 'completed', 200.00, '2026-12-05'),
    (3, 102, 'pending', 80.00, '2026-12-02'),
    (4, 102, 'completed', 150.00, '2026-12-08'),
    (5, 103, 'completed', 300.00, '2026-12-03'),
    (6, 103, 'completed', 180.00, '2026-12-10'),
    (7, 101, 'pending', 90.00, '2026-12-09')
AS orders (
    order_id,
    customer_id,
    status,
    amount,
    order_date
);

with ordered_orders as (
    select customer_id,
           order_id,
           status,
           amount,
           order_date,
           row_number() over(
            partition by customer_id
            order by order_date desc, order_id desc
           ) as rn
    from orders
)
select customer_id,
       order_id,
       status,
       amount,
       order_date
from ordered_orders
where rn = 1
;

CREATE OR REPLACE TEMP VIEW city_orders AS
SELECT *
FROM VALUES
    (1, 'Auckland', 120.00),
    (2, 'Auckland', 200.00),
    (3, 'Auckland', 200.00),
    (4, 'Auckland', 150.00),
    (5, 'Christchurch', 300.00),
    (6, 'Christchurch', 180.00),
    (7, 'Christchurch', 180.00),
    (8, 'Christchurch', 100.00)
AS city_orders (
    order_id,
    city,
    amount
);

with ranked_orders as (
    select city,
           order_id,
           amount,
           rank() over(
            partition by city
            order by amount desc
           ) as rank
    from city_orders
)

select city,
       order_id,
       amount,
       rank
from ranked_orders
where rank <= 2
;
