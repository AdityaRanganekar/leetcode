# 525. Contiguous Array
# Difficulty: Medium
# https://leetcode.com/problems/contiguous-array/
# Runtime: 109 ms | Memory: 15.5 MB

class Solution(object):
    def findMaxLength(self, nums):
        # Maps elevation (running sum) -> earliest index where it occurred
        # Seeded with 0 at index -1 to handle balanced subarrays starting at index 0
        first_seen = {0: -1}
        running = 0
        best = 0

        for i, num in enumerate(nums):
            # Transform: 1 -> +1, 0 -> -1
            if num == 1:
                running += 1
            else:
                running -= 1

            if running in first_seen:
                # We returned to a previous elevation -> subarray between them sums to 0
                best = max(best, i - first_seen[running])
            else:
                # Only store the FIRST occurrence to maximize (i - first_seen[running])
                first_seen[running] = i

        return best
