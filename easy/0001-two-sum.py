# 1. Two Sum
# Difficulty: Easy
# https://leetcode.com/problems/two-sum/
# Runtime: 2 ms | Memory: 12.9 MB

class Solution(object):
    def twoSum(self, nums, target):
        seen={}

        for i, num in enumerate(nums):
            diff = target- num

            if diff in seen:
                return(seen[diff],i)
            seen[num]=i
