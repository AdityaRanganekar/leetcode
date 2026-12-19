# 215. Kth Largest Element in an Array
# Difficulty: Medium
# https://leetcode.com/problems/kth-largest-element-in-an-array/
# Runtime: 265 ms | Memory: 20 MB

class Solution(object):
    def findKthLargest(self, nums, k):
        heap = nums[:k]
        heapq.heapify(heap)
        for num in nums[k:]:
            if num > heap[0]:
                heapq.heapreplace(heap, num)
        return heap[0]
