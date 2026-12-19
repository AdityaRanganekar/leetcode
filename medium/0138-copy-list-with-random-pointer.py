# 138. Copy List with Random Pointer
# Difficulty: Medium
# https://leetcode.com/problems/copy-list-with-random-pointer/
# Runtime: 42 ms | Memory: 12.9 MB

class Solution:
    def copyRandomList(self, head):
        old_to_new = {None: None}
        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            copy = old_to_new[curr]
            copy.next = old_to_new[curr.next]
            copy.random = old_to_new[curr.random]
            curr = curr.next
        return old_to_new[head]
