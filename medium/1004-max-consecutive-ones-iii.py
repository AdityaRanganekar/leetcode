# 1004. Max Consecutive Ones III
# Difficulty: Medium
# https://leetcode.com/problems/max-consecutive-ones-iii/
# Runtime: 113 ms | Memory: 13.6 MB

class Solution(object):
    def longestOnes(self, nums, k):
        l=0
        zeros=0
        best=0

        for r, z in enumerate(nums):
            if z==0:
                zeros+=1
            
            while zeros>k:
                if nums[l]==0:
                    zeros-=1
                l+=1
            
            best= max(best, r-l+1)
        
        return best
