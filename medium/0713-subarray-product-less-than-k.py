# 713. Subarray Product Less Than K
# Difficulty: Medium
# https://leetcode.com/problems/subarray-product-less-than-k/
# Runtime: 36 ms | Memory: 13.6 MB

class Solution:
    def numSubarrayProductLessThanK(self, nums, k):
        # GUARD: All numbers in nums are >= 1, so no product can ever be strictly < 1.
        # Without this, the while loop below would push `l` out of bounds!
        if k <= 1:
            return 0

        prod = 1   # Running product of the current window [l ... r]
        l = 0
        count = 0

        # 1. Expand the window by multiplying the new right element
        for r, num in enumerate(nums):
            prod *= num

            # 2. Product is too big -> shrink from the left by dividing out nums[l]
            while prod >= k:
                prod //= nums[l]
                l += 1

            # 3. Window [l ... r] is valid -> add all subarrays ending at `r`
            count += r - l + 1

        return count
