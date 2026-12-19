-- 602. Friend Requests II: Who Has the Most Friends
-- Difficulty: Medium
-- https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/
-- Runtime: 975 ms | Memory: 0B

WITH AllFriends AS (
    SELECT requester_id AS id FROM RequestAccepted
    UNION ALL
    SELECT accepter_id AS id FROM RequestAccepted
)
SELECT id, COUNT(*) AS num
FROM AllFriends
GROUP BY id
ORDER BY num DESC
LIMIT 1;
