# 162. Find Peak Element
# Difficulty: Medium
# https://leetcode.com/problems/find-peak-element/
# Runtime: 1 ms | Memory: 12.4 MB

class Solution(object):
    def findPeakElement(self, nums):
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] < nums[mid + 1]:
                l = mid + 1
            else:
                r = mid
        return l
