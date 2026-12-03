-- 197. Rising Temperature
-- Difficulty: Easy
-- https://leetcode.com/problems/rising-temperature/
-- Runtime: 361 ms | Memory: 0B

Select
    w2.id
From Weather w1
Join Weather w2 on w1.recordDate= Date_SUB(w2.recordDate, Interval 1 Day)
Where w2.temperature > w1.temperature;
