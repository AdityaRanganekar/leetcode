-- 1321. Restaurant Growth
-- Difficulty: Medium
-- https://leetcode.com/problems/restaurant-growth/
-- Runtime: 373 ms | Memory: 0B

WITH Daily AS (
    SELECT visited_on, SUM(amount) AS daily_amt
    FROM Customer
    GROUP BY visited_on
),
Windowed AS (
    SELECT
        visited_on,
        SUM(daily_amt) OVER (
            ORDER BY visited_on
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS amount,
        ROUND(AVG(daily_amt) OVER (
            ORDER BY visited_on
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ), 2) AS average_amount,
        ROW_NUMBER() OVER (ORDER BY visited_on) AS rn
    FROM Daily
)
SELECT visited_on, amount, average_amount
FROM Windowed
WHERE rn >= 7
ORDER BY visited_on;
