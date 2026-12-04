-- 1661. Average Time of Process per Machine
-- Difficulty: Easy
-- https://leetcode.com/problems/average-time-of-process-per-machine/
-- Runtime: 1590 ms | Memory: 0B

SELECT
    s.machine_id,
    -- Subtract start from end for each process, average them, and round to 3 decimals
    ROUND(AVG(e.timestamp - s.timestamp), 3) AS processing_time
FROM Activity s              -- Treat `s` as our table of START events
JOIN Activity e              -- Treat `e` as our table of END events
  ON s.machine_id = e.machine_id       -- Must be the same machine
 AND s.process_id = e.process_id       -- Must be the same process
 AND s.activity_type = 'start'         -- Left side is strictly 'start'
 AND e.activity_type = 'end'           -- Right side is strictly 'end'
GROUP BY s.machine_id;       -- One summary row per machine
