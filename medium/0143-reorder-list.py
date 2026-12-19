# 143. Reorder List
# Difficulty: Medium
# https://leetcode.com/problems/reorder-list/
# Runtime: 7 ms | Memory: 30 MB

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        if not head or not head.next:
            return

        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second= slow.next
        slow.next = None

        before = None
        while second:
            after= second.next
            second.next=before
            before=second
            second=after
        
        first= head
        second = before

        while second:
            tmp1 = first.next
            tmp2 = second.next

            first.next =second
            second.next = tmp1

            first = tmp1
            second = tmp2
