# 19. Remove Nth Node From End of List
# Difficulty: Medium
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# Runtime: 2 ms | Memory: 12.1 MB

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        dummy = ListNode()
        dummy.next = head

        slow = dummy
        fast = head
         
        for i in range(n):
            fast= fast.next

        while fast:
            slow=slow.next
            fast=fast.next
        
        temp = slow.next
        slow.next = slow.next.next
        temp.next = None

        return dummy.next
