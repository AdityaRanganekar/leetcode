# 1011. Capacity To Ship Packages Within D Days
# Difficulty: Medium
# https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
# Runtime: 226 ms | Memory: 15.3 MB

class Solution:
    def shipWithinDays(self, weights, days) :
        def can_ship(cap) :
            used_days = 1
            curr_load = 0
            for w in weights:
                if curr_load + w > cap:
                    used_days += 1
                    curr_load = 0
                curr_load += w
            return used_days <= days

        l, r = max(weights), sum(weights)
        while l < r:
            mid = (l + r) // 2
            if can_ship(mid):
                r = mid
            else:
                l = mid + 1
        return l
