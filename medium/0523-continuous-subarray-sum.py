# 523. Continuous Subarray Sum
# Difficulty: Medium
# https://leetcode.com/problems/continuous-subarray-sum/
# Runtime: 67 ms | Memory: 30.9 MB

class Solution(object):
    def checkSubarraySum(self, nums, k):
        first_mod = {0: -1}
        running_mod = 0
        for i, num in enumerate(nums):
            running_mod = (running_mod + num) % k
            if running_mod in first_mod:
                if i - first_mod[running_mod] >= 2:
                    return True
            else:
                first_mod[running_mod] = i
        return False
