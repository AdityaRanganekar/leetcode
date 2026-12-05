# 724. Find Pivot Index
# Difficulty: Easy
# https://leetcode.com/problems/find-pivot-index/
# Runtime: 7 ms | Memory: 13 MB

class Solution(object):
    def pivotIndex(self, nums):
        total = sum(nums)  # Total sum of the entire array
        left_sum = 0       # Running sum of elements strictly to the left of i

        for i, num in enumerate(nums):
            # Right sum is whatever remains after removing left_sum and the pivot itself
            right_sum = total - left_sum - num

            if left_sum == right_sum:
                return i   # Found the leftmost pivot

            # Add current number to left_sum AFTER checking, since the pivot isn't part of either side
            left_sum += num

        return -1          # No pivot index exists
