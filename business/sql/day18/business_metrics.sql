CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (1, 101, '2026-01-05 10:00:00', 100, 'completed'),
    (2, 101, '2026-01-10 14:00:00', 200, 'completed'),
    (3, 101, '2026-01-15 09:00:00', 150, 'cancelled'),
    (4, 102, '2026-01-03 11:00:00', 300, 'completed'),
    (5, 102, '2026-01-08 16:00:00', 250, 'completed'),
    (6, 103, '2026-01-07 13:00:00', 180, 'cancelled'),
    (7, 104, '2026-01-02 09:00:00', 500, 'completed'),
    (8, 104, '2026-01-20 18:00:00', 350, 'completed')
AS orders(order_id, customer_id, order_time, amount, status);

with agg_orders as (
    select customer_id,
           count(*) as total_orders,
           sum(
            case when status = "completed" then 1
            else 0 end
           ) as completed_orders
    from orders
    group by customer_id
)
select customer_id,
       total_orders,
       completed_orders,
       round(
        completed_orders * 100 / nullif(total_orders, 0),
        2
       ) as completion_rate
from agg_orders
;

