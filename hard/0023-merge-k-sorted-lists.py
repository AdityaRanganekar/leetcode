# 23. Merge k Sorted Lists
# Difficulty: Hard
# https://leetcode.com/problems/merge-k-sorted-lists/
# Runtime: 16 ms | Memory: 17.8 MB

import heapq

class Solution:
    def mergeKLists(self, lists):
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        dummy = tail = ListNode(0)
        while heap:
            _, i, node = heapq.heappop(heap)
            tail.next = node
            tail = tail.next
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next
