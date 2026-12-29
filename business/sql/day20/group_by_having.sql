CREATE OR REPLACE TEMP VIEW orders AS
SELECT *
FROM VALUES
    (1, 101, 'completed', 120.00),
    (2, 102, 'pending', 80.00),
    (3, 101, 'completed', 200.00),
    (4, 103, 'cancelled', 50.00),
    (5, 102, 'completed', 150.00),
    (6, 104, 'completed', 300.00),
    (7, 101, 'pending', 100.00)
AS orders (
    order_id,
    customer_id,
    status,
    amount
);

select customer_id,
       count(order_id) as completed_orders,
       sum(amount) as total_amount
from orders
where status = 'completed'
group by customer_id
having count(order_id) >= 2
order by total_amount desc
;