# 18. 4Sum
# Difficulty: Medium
# https://leetcode.com/problems/4sum/
# Runtime: 24 ms | Memory: 12.1 MB

class Solution:
    def fourSum(self, nums, target):
        # 1. Sort the array so we can use two pointers and easily skip duplicates
        nums.sort()
        n = len(nums)
        res = []

        # 2. First loop: pick the 1st number (leave room for 3 more numbers)
        for i in range(n - 3):
            # Skip duplicate values for the 1st number so we don't repeat quadruplets
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # PRUNING (Too Big): The smallest possible sum starting at i is already > target.
            # Since the array is sorted, any larger i will also be too big, so stop completely.
            if nums[i] + nums[i+1] + nums[i+2] + nums[i+3] > target:
                break

            # PRUNING (Too Small): Even with the 3 largest numbers, the sum is still < target.
            # This i is too small, so skip to the next larger i.
            if nums[i] + nums[n-3] + nums[n-2] + nums[n-1] < target:
                continue

            # 3. Second loop: pick the 2nd number (leave room for 2 more numbers)
            for j in range(i + 1, n - 2):
                # Skip duplicate values for the 2nd number.
                # Note: j > i + 1 (not j > 0) allows nums[j] to equal nums[i] (e.g., [-1, -1, 1, 1])
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # PRUNING (Too Big): Smallest sum with current i and j is > target -> break inner loop
                if nums[i] + nums[j] + nums[j+1] + nums[j+2] > target:
                    break

                # PRUNING (Too Small): Largest sum with current i and j is < target -> try next j
                if nums[i] + nums[j] + nums[n-2] + nums[n-1] < target:
                    continue

                # 4. Two Pointers: find the remaining 2 numbers in the subarray [j+1 ... n-1]
                l, r = j + 1, n - 1
                while l < r:
                    total = nums[i] + nums[j] + nums[l] + nums[r]

                    if total == target:
                        # Found a valid quadruplet
                        res.append([nums[i], nums[j], nums[l], nums[r]])
                        # Move both pointers inward to look for other pairs
                        l += 1
                        r -= 1
                        # Skip duplicate values on the left pointer
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                        # Skip duplicate values on the right pointer
                        while l < r and nums[r] == nums[r + 1]:
                            r -= 1
                    elif total < target:
                        # Sum is too small -> move left pointer right to increase the sum
                        l += 1
                    else:
                        # Sum is too large -> move right pointer left to decrease the sum
                        r -= 1

        return res
