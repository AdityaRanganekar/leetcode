-- 570. Managers with at Least 5 Direct Reports
-- Difficulty: Medium
-- https://leetcode.com/problems/managers-with-at-least-5-direct-reports/
-- Runtime: 777 ms | Memory: 0B


SELECT e.name
FROM Employee e
JOIN (
    SELECT managerId
    FROM Employee
    GROUP BY managerId
    HAVING COUNT(id) >= 5
) m ON e.id = m.managerId;
