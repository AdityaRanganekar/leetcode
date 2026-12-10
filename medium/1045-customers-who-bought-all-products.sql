-- 1045. Customers Who Bought All Products
-- Difficulty: Medium
-- https://leetcode.com/problems/customers-who-bought-all-products/
-- Runtime: 799 ms | Memory: 0B

SELECT customer_id
FROM Customer
GROUP BY customer_id
HAVING COUNT(DISTINCT product_key) = (SELECT COUNT(*) FROM Product);
