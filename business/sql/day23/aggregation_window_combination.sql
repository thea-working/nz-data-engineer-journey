CREATE OR REPLACE TEMP VIEW orders AS
SELECT *
FROM VALUES
    (1, 101, 'completed', 120.0, '2026-12-01'),
    (2, 101, 'completed', 200.0, '2026-12-05'),
    (3, 102, 'pending',    80.0, '2026-12-02'),
    (4, 102, 'completed', 150.0, '2026-12-08'),
    (5, 103, 'completed', 300.0, '2026-12-03'),
    (6, 103, 'completed', 180.0, '2026-12-10'),
    (7, 101, 'pending',    90.0, '2026-12-09')
AS orders (order_id, customer_id, status, amount, order_date);

select customer_id,
       count(order_id) as total_orders,
       count(
        case when status = 'completed' then order_id
        end
       ) as completed_orders,
       sum(amount) as total_amount
from orders
group by customer_id
;

with completed_orders as (
    select customer_id,
           sum(
            case when status = 'completed' then amount
                 else 0
                 end
           ) as completed_amount
    from orders
    group by customer_id
),
ranked_orders as (
    select customer_id,
           completed_amount,
           dense_rank() over(
            order by completed_amount desc
           ) as revenue_rank
    from completed_orders
)
select customer_id,
       completed_amount,
       revenue_rank
from ranked_orders
where revenue_rank <= 2
;
