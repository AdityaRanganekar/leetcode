# 73. Set Matrix Zeroes
# Difficulty: Medium
# https://leetcode.com/problems/set-matrix-zeroes/
# Runtime: 10 ms | Memory: 13.7 MB

class Solution(object):
    def setZeroes(self, matrix):
        m, n = len(matrix), len(matrix[0])
        col0_zero = False

        for r in range(m):
            if matrix[r][0] == 0:
                col0_zero = True
            for c in range(1, n):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0

        for r in range(m - 1, -1, -1):
            for c in range(n - 1, 0, -1):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0
            if col0_zero:
                matrix[r][0] = 0
