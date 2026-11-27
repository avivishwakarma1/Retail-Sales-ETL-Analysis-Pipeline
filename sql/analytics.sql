-- 1. Total revenue
SELECT ROUND(SUM(total_amount), 2) AS total_revenue
FROM sales;

-- 2. Monthly revenue
SELECT order_month,
       ROUND(SUM(total_amount), 2) AS monthly_revenue
FROM sales
GROUP BY order_month
ORDER BY order_month;

-- 3. Top products
SELECT product_name,
       SUM(quantity) AS units_sold,
       ROUND(SUM(total_amount), 2) AS revenue
FROM sales
GROUP BY product_name
ORDER BY revenue DESC;

-- 4. Category-wise revenue
SELECT category, ROUND(SUM(total_amount), 2) AS revenue
FROM sales
GROUP BY category
ORDER BY revenue DESC;

-- 5. Customer spending
SELECT customer_name, city,
       ROUND(SUM(total_amount), 2) AS spending
FROM sales
GROUP BY customer_id, customer_name, city
ORDER BY spending DESC;

-- 6. Average order value
SELECT ROUND(AVG(total_amount), 2) AS average_order_value
FROM sales;
