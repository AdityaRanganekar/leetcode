# 240. Search a 2D Matrix II
# Difficulty: Medium
# https://leetcode.com/problems/search-a-2d-matrix-ii/
# Runtime: 120 ms | Memory: 18.2 MB

class Solution(object):
    def searchMatrix(self, matrix, target):
        m, n = len(matrix), len(matrix[0])
        r, c = 0, n - 1
        while r < m and c >= 0:
            if matrix[r][c] == target:
                return True
            elif matrix[r][c] > target:
                c -= 1
            else:
                r += 1
        return False
