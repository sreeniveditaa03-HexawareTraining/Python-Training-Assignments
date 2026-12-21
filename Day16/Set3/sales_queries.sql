-- Revenue per category
SELECT
    category,
    SUM(price * quantity) AS total_revenue
FROM Sales
WHERE price IS NOT NULL
GROUP BY category;


-- Top 3 customers
SELECT TOP 3
    customer,
    SUM(price * quantity) AS total_sales
FROM Sales
WHERE price IS NOT NULL
GROUP BY customer
ORDER BY total_sales DESC;


-- Month-wise sales
SELECT
    FORMAT(order_date, 'yyyy-MM') AS sales_month,
    SUM(price * quantity) AS total_sales
FROM Sales
WHERE price IS NOT NULL
GROUP BY FORMAT(order_date, 'yyyy-MM');
