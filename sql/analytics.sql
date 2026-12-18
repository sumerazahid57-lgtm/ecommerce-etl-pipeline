SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.quantity) AS total_items_sold,
    SUM(o.quantity * p.unit_price) AS total_revenue
FROM ecommerce.orders o
JOIN ecommerce.products p
    ON o.product_id = p.product_id;


SELECT
    p.category,
    SUM(o.quantity) AS total_items_sold,
    SUM(o.quantity * p.unit_price) AS category_revenue
FROM ecommerce.orders o
JOIN ecommerce.products p
    ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY category_revenue DESC;


SELECT
    p.product_name,
    SUM(o.quantity) AS units_sold,
    SUM(o.quantity * p.unit_price) AS total_revenue
FROM ecommerce.orders o
JOIN ecommerce.products p
    ON o.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY units_sold DESC, total_revenue DESC;


SELECT
    c.customer_name,
    c.city,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.quantity * p.unit_price) AS total_spent
FROM ecommerce.orders o
JOIN ecommerce.customers c
    ON o.customer_id = c.customer_id
JOIN ecommerce.products p
    ON o.product_id = p.product_id
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY total_spent DESC;


SELECT
    o.order_date,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.quantity) AS items_sold,
    SUM(o.quantity * p.unit_price) AS daily_revenue
FROM ecommerce.orders o
JOIN ecommerce.products p
    ON o.product_id = p.product_id
GROUP BY o.order_date
ORDER BY o.order_date;
