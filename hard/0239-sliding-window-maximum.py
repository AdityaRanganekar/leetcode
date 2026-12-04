# 239. Sliding Window Maximum
# Difficulty: Hard
# https://leetcode.com/problems/sliding-window-maximum/
# Runtime: 270 ms | Memory: 27.6 MB

from collections import deque

class Solution:
    def maxSlidingWindow(self, nums, k) :
        dq = deque()  # Stores INDICES; their values are strictly decreasing front -> back
        res = []

        for i, num in enumerate(nums):
            # 1. Remove the front index if it has slid out of the window [i - k + 1 ... i]
            if dq and dq[0] <= i - k:
                dq.popleft()

            # 2. Maintain decreasing order: pop any older elements that are <= current num
            while dq and nums[dq[-1]] <= num:
                dq.pop()

            # 3. Add current index as a contender
            dq.append(i)

            # 4. Once we have a full window of size k, the front is always the window max
            if i >= k - 1:
                res.append(nums[dq[0]])

        return res
