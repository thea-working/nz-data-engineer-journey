CREATE OR REPLACE TEMP VIEW orders AS
SELECT *
FROM VALUES
    (1, 101, 120.00, '2026-12-01'),
    (2, 101, 200.00, '2026-12-05'),
    (3, 101, 150.00, '2026-12-09'),
    (4, 102, 80.00, '2026-12-02'),
    (5, 102, 180.00, '2026-12-06'),
    (6, 102, 250.00, '2026-12-10')
AS orders (
    order_id,
    customer_id,
    amount,
    order_date
);

with previous_orders as (
    select order_id,
           customer_id,
           amount,
           order_date,
           lag(amount) over(
            partition by customer_id
            order by order_date
           ) as previous_amount
    from orders
)
select order_id,
       customer_id,
       order_date,
       amount,
       previous_amount,
       amount - previous_amount as amount_diff
from previous_orders
order by customer_id,order_date
;

with next_orders as (
    select order_id,
           customer_id,
           amount,
           order_date,
           lead(amount) over(
            partition by customer_id
            order by order_date
           ) as next_amount
    from orders
)
select order_id,
       customer_id,
       order_date,
       amount,
       next_amount,
       next_amount - amount as next_amount_diff
from next_orders
order by customer_id,order_date
;