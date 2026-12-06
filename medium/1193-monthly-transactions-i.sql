-- 1193. Monthly Transactions I
-- Difficulty: Medium
-- https://leetcode.com/problems/monthly-transactions-i/
-- Runtime: 540 ms | Memory: 0B

# Write your MySQL query statement below
SELECT
    SUBSTR(CAST(trans_date AS CHAR), 1, 7) AS month, -- MySQL: LEFT(trans_date, 7) | PG: TO_CHAR(trans_date, 'YYYY-MM')
    country,
    COUNT(id) AS trans_count,
    SUM(CASE WHEN state = 'approved' THEN 1 ELSE 0 END) AS approved_count,
    SUM(amount) AS trans_total_amount,
    SUM(CASE WHEN state = 'approved' THEN amount ELSE 0 END) AS approved_total_amount
FROM Transactions
GROUP BY 1, country;
