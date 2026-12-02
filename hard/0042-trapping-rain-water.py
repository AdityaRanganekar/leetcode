# 42. Trapping Rain Water
# Difficulty: Hard
# https://leetcode.com/problems/trapping-rain-water/
# Runtime: 11 ms | Memory: 13.3 MB

class Solution:
    def trap(self, height):
        if not height:
            return 0

        # Start pointers at both ends; record the highest wall seen on each side
        l, r = 0, len(height) - 1
        l_max, r_max = height[l], height[r]
        water = 0

        while l < r:
            # Whichever side has the smaller max wall is the bottleneck
            if l_max < r_max:
                l += 1
                # Update l_max BEFORE calculating water so we never add a negative number
                l_max = max(l_max, height[l])
                # If height[l] is a new tallest wall, l_max - height[l] is 0
                water += l_max - height[l]
            else:
                r -= 1
                # Same logic for the right side
                r_max = max(r_max, height[r])
                water += r_max - height[r]

        return water
