# 974. Subarray Sums Divisible by K
# Difficulty: Medium
# https://leetcode.com/problems/subarray-sums-divisible-by-k/
# Runtime: 40 ms | Memory: 14.6 MB

class Solution(object):
    def subarraysDivByK(self, nums, k):
        # Maps remainder -> how many times we've seen this remainder so far
        # Seeded with {0: 1} so subarrays starting at index 0 with sum % k == 0 are counted
        rem_count = {0: 1}
        prefix_mod = 0
        ans = 0

        for num in nums:
            # Update running remainder (Python's % always returns 0 to k-1 even for negatives)
            prefix_mod = (prefix_mod + num) % k

            # Every previous prefix with this same remainder forms a valid subarray ending here
            ans += rem_count.get(prefix_mod, 0)

            # Record this remainder for future subarrays
            rem_count[prefix_mod] = rem_count.get(prefix_mod, 0) + 1

        return ans
