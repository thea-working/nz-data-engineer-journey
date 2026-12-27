CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (1, 101, '2026-02-01', 100, 'completed'),
    (2, 101, '2026-02-03', 200, 'cancelled'),
    (3, 101, '2026-02-05', 150, 'completed'),
    (4, 102, '2026-02-02', 300, 'completed'),
    (5, 102, '2026-02-06', 250, 'pending'),
    (6, 103, '2026-02-04', 180, 'cancelled'),
    (7, 103, '2026-02-08', 220, 'pending'),
    (8, 104, '2026-02-03', 500, 'completed'),
    (9, 104, '2026-02-09', 350, 'completed'),
    (10, 105, '2026-02-10', 400, 'pending'),
    (11, 106, '2026-02-11', 600, 'completed')
AS orders(order_id, customer_id, order_date, amount, status);

select customer_id,
       count(order_id) as total_orders,
       sum(case when status = 'completed' then 1 else 0 end) as completed_orders,
       sum(case when status = 'cancelled' then 1 else 0 end) as cancelled_orders,
       sum(case when status = 'pending' then 1 else 0 end) as pending_orders
from orders
group by customer_id
;

select customer_id,
       total_orders,
       round(completed_orders * 100 / total_orders, 2) as completion_rate,
       round(cancelled_orders * 100 / total_orders, 2) as cancellation_rate
from (
    select customer_id,
           count(order_id) as total_orders,
           sum(case when status = 'completed' then 1 else 0 end) as completed_orders,
           sum(case when status = 'cancelled' then 1 else 0 end) as cancelled_orders,
           sum(case when status = 'pending' then 1 else 0 end) as pending_orders
    from orders
    group by customer_id
) t
;

with customer_orders as (
    select customer_id,
           count(order_id) as total_orders,
           sum(case when status = 'completed' then 1 else 0 end) as completed_orders,
           sum(case when status = 'cancelled' then 1 else 0 end) as cancelled_orders,
           sum(case when status = 'pending' then 1 else 0 end) as pending_orders
    from orders
    group by customer_id
)
select customer_id,
       completed_orders,
       cancelled_orders,
       pending_orders,
       case when cancelled_orders > 0 and pending_orders > 0 then 'has_cancelled_and_pending'
            when cancelled_orders > 0 then 'has_cancelled'
            when pending_orders > 0  then 'has_pending'
            else 'completed_only'
       end as customer_category
from customer_orders
;