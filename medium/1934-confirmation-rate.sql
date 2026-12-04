-- 1934. Confirmation Rate
-- Difficulty: Medium
-- https://leetcode.com/problems/confirmation-rate/
-- Runtime: 679 ms | Memory: 0B

SELECT
    s.user_id,
    -- Average of 1.0s and 0.0s equals (confirmed / total_requests)
    -- For users with 0 requests, c.action is NULL -> maps to 0.0 -> AVG is 0.00
    ROUND(
        AVG(CASE WHEN c.action = 'confirmed' THEN 1.0 ELSE 0.0 END),
        2
    ) AS confirmation_rate
FROM Signups s
LEFT JOIN Confirmations c
  ON s.user_id = c.user_id   -- Keep all users from Signups, even with no matches
GROUP BY s.user_id;          -- One confirmation rate per user
