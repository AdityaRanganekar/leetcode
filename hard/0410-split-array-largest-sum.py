# 410. Split Array Largest Sum
# Difficulty: Hard
# https://leetcode.com/problems/split-array-largest-sum/
# Runtime: 3 ms | Memory: 12.4 MB

class Solution(object):
    def splitArray(self, nums, k):
        def can_split(max_sum):
            subarrays = 1
            curr = 0
            for num in nums:
                if curr + num > max_sum:
                    subarrays += 1
                    curr = 0
                curr += num
            return subarrays <= k

        l, r = max(nums), sum(nums)
        while l < r:
            mid = (l + r) // 2
            if can_split(mid):
                r = mid
            else:
                l = mid + 1
        return l
