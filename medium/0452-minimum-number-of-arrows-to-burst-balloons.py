# 452. Minimum Number of Arrows to Burst Balloons
# Difficulty: Medium
# https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/
# Runtime: 136 ms | Memory: 43.9 MB

class Solution(object):
    def findMinArrowShots(self, points):
        points.sort(key=lambda x: x[1])
        arrows = 1
        arrow_pos = points[0][1]
        for start, end in points[1:]:
            if start > arrow_pos:
                arrows += 1
                arrow_pos = end
        return arrows
