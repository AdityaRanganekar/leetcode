-- 1070. Product Sales Analysis III
-- Difficulty: Medium
-- https://leetcode.com/problems/product-sales-analysis-iii/
-- Runtime: 1517 ms | Memory: 0B

# Write your MySQL query statement below
SELECT
    product_id,
    year AS first_year,
    quantity,
    price
FROM Sales
WHERE (product_id, year) IN (
    SELECT product_id, MIN(year)
    FROM Sales
    GROUP BY product_id
);
