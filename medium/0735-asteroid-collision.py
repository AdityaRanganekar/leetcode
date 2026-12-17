# 735. Asteroid Collision
# Difficulty: Medium
# https://leetcode.com/problems/asteroid-collision/
# Runtime: 8 ms | Memory: 13 MB

class Solution(object):
    def asteroidCollision(self, asteroids):
        stack = []
        for a in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and a < 0:
                if stack[-1] < -a:
                    stack.pop()
                elif stack[-1] == -a:
                    stack.pop()
                    alive = False
                else:
                    alive = False
            if alive:
                stack.append(a)
        return stack
