# 973. K Closest Points to Origin
# Difficulty: Medium
# https://leetcode.com/problems/k-closest-points-to-origin/
# Runtime: 73 ms | Memory: 18.3 MB

import heapq

class Solution:
    def kClosest(self, points, k):
        heap = []
        for x, y in points:
            dist = -(x * x + y * y)
            if len(heap) < k:
                heapq.heappush(heap, (dist, x, y))
            elif dist > heap[0][0]:
                heapq.heapreplace(heap, (dist, x, y))
        return [[x, y] for _, x, y in heap]
