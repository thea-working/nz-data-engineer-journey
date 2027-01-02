CREATE OR REPLACE TEMP VIEW customers AS
SELECT *
FROM VALUES
    (101, 'Alice', 'Auckland'),
    (102, 'Bob', 'Christchurch'),
    (103, 'Charlie', 'Wellington'),
    (104, 'David', 'Hamilton')
AS customers (customer_id, customer_name, city);

CREATE OR REPLACE TEMP VIEW orders AS
SELECT *
FROM VALUES
    (1, 101, 120.0, 'completed'),
    (2, 102, 80.0, 'pending'),
    (3, 101, 200.0, 'completed'),
    (4, 105, 150.0, 'completed'),
    (5, 103, 90.0, 'cancelled')
AS orders (order_id, customer_id, amount, status);

select o.order_id as order_id,
       o.customer_id as customer_id,
       c.customer_name as customer_name,
       c.city as city,
       o.amount as amount,
       o.status as status
from orders o
left join customers c
on o.customer_id = c.customer_id
;

CREATE OR REPLACE TEMP VIEW customers AS
SELECT *
FROM VALUES
    (101, 'Alice'),
    (101, 'Alice'),
    (102, 'Bob'),
    (103, 'Charlie'),
    (104, 'David')
AS customers (customer_id, customer_name);


CREATE OR REPLACE TEMP VIEW addresses AS
SELECT *
FROM VALUES
    (101, 'Auckland'),
    (101, 'Wellington'),
    (102, 'Christchurch'),
    (103, 'Wellington'),
    (104, 'Hamilton')
AS addresses (customer_id, city);


CREATE OR REPLACE TEMP VIEW orders AS
SELECT *
FROM VALUES
    (1, 101, 120.0),
    (2, 102, 80.0),
    (3, 103, 200.0),
    (4, 105, 150.0)
AS orders (order_id, customer_id, amount);

with distinct_customers as (
    select customer_id,
           first(customer_name) as customer_name
    from customers
    group by customer_id
),
distinct_addresses as (
    select customer_id,
           first(city) as city
    from addresses
    group by customer_id
)
select o.order_id as order_id,
       o.customer_id as customer_id,
       c.customer_name as customer_name,
       a.city as city,
       o.amount as amount
from orders o
left join distinct_customers c
on o.customer_id = c.customer_id
left join distinct_addresses a
on o.customer_id = a.customer_id
;
