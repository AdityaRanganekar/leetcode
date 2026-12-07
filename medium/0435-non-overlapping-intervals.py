# 435. Non-overlapping Intervals
# Difficulty: Medium
# https://leetcode.com/problems/non-overlapping-intervals/
# Runtime: 124 ms | Memory: 45.4 MB

class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda x: x[1])
        prev_end = float('-inf')
        removals = 0
        for start, end in intervals:
            if start >= prev_end:
                prev_end = end
            else:
                removals += 1
        return removals
