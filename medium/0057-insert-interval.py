# 57. Insert Interval
# Difficulty: Medium
# https://leetcode.com/problems/insert-interval/
# Runtime: 1 ms | Memory: 13.8 MB

class Solution:
    def insert(self, intervals, newInterval) :
        res = []
        i, n = 0, len(intervals)

        while i < n and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        res.append(newInterval)

        while i < n:
            res.append(intervals[i])
            i += 1
        return res
